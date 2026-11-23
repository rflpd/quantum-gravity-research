#include <pybind11/pybind11.h>
#include <pybind11/stl.h>
#include <pybind11/eigen.h>
#include <algorithm>
#include <limits>
#include <stdexcept>
#include "tudat/simulation/estimation_setup/createLightTimeCorrection.h"
#include "tudat/simulation/environment_setup/defaultBodies.h"
#include "tudat/interface/sofa/sofaTimeConversions.h"

namespace py = pybind11;
namespace om = tudat::observation_models;
namespace io = tudat::input_output;
namespace ss = tudat::simulation_setup;
namespace eo = tudat::earth_orientation;
namespace ba = tudat::basic_astrodynamics;
using Interval = std::pair<double, double>;
using Key = std::pair<std::string, std::string>;

double covered_epoch(double time, const std::vector<Interval>& intervals) {
    if (!std::isfinite(time) || intervals.empty()) {
        throw std::runtime_error("Invalid epoch or empty calibration coverage");
    }
    const auto next = std::upper_bound(intervals.begin(), intervals.end(), time,
        [](double t, const Interval& interval) { return t < interval.first; });
    if (next != intervals.begin() && time <= (next - 1)->second) {
        return time;
    }
    const double tolerance = 8.0 * (std::nextafter(std::abs(time), INFINITY) - std::abs(time));
    double nearest = std::numeric_limits<double>::infinity();
    if (next != intervals.begin()) nearest = (next - 1)->second;
    if (next != intervals.end() && std::abs(next->first - time) < std::abs(nearest - time)) {
        nearest = next->first;
    }
    if (std::abs(nearest - time) <= tolerance) return nearest;
    throw std::runtime_error("Uncovered ionosphere UTC epoch " + std::to_string(time));
}

class StationReference : public om::TabulatedMediaReferenceCorrection {
public:
    StationReference(std::shared_ptr<om::TabulatedMediaReferenceCorrectionManager> original,
                     std::shared_ptr<eo::TerrestrialTimeScaleConverter> converter,
                     Eigen::Vector3d position, std::vector<Interval> intervals):
        original_(original), converter_(converter), position_(position), intervals_(intervals) {}

    double station_utc(double tdb) {
        // This adapter is validated only for the two 2015 pilot months, without leap seconds.
        if (!std::isfinite(tdb) || tdb < 473342400.0 || tdb >= 478440000.0) {
            throw std::runtime_error("Station timing adapter is limited to January-February 2015");
        }
        return converter_->getCurrentTime<double>(ba::tdb_scale, ba::utc_scale, tdb, position_);
    }

    double evaluate_tdb(double tdb) {
        const double utc = station_utc(tdb);
        const double selected = covered_epoch(utc, intervals_);
        ++calls_;
        if (selected != utc) ++snaps_;
        max_snap_ = std::max(max_snap_, std::abs(selected - utc));
        return original_->computeMediaCorrection(selected);
    }

    double computeReferenceCorrection(double approximate_utc) override {
        // Undo precisely the v1.0.0 TT-for-TDB conversion before applying full station conversion.
        return evaluate_tdb(tudat::sofa_interface::convertUTCtoTT(approximate_utc));
    }

    std::size_t calls_ = 0, snaps_ = 0;
    double max_snap_ = 0;
    Eigen::Vector3d position_;

private:
    std::shared_ptr<om::TabulatedMediaReferenceCorrectionManager> original_;
    std::shared_ptr<eo::TerrestrialTimeScaleConverter> converter_;
    std::vector<Interval> intervals_;
};

class IonosphereTable {
public:
    IonosphereTable(const std::vector<std::string>& filenames,
                    const std::vector<std::string>& stations) {
        std::vector<std::shared_ptr<io::CspRawFile>> files;
        for (const auto& name: filenames) files.push_back(std::make_shared<io::CspRawFile>(name));
        const std::map<int, std::string> spacecraft = {{236, "MESSENGER"}};
        auto original = om::extractIonosphericCorrection(files, spacecraft, {});
        std::map<Key, std::map<om::ObservableType, std::vector<Interval>>> bounds;
        for (const auto& file: files) {
            for (const auto& raw: file->getCspCommands()) {
                auto command = std::dynamic_pointer_cast<io::AtmosphericCorrectionCspCommand>(raw);
                if (!command) throw std::runtime_error("Non-atmospheric CSP command");
                if (command->modelIdentifier_ != "CHPART") continue;
                const auto source = io::getSourceName(command->sourceSpecifier_, command->sourceId_, spacecraft, {});
                for (const auto& station: io::getGroundStationsNames(command->groundStationsId_)) {
                    for (auto type: io::getBaseObservableTypes(command->dataTypesIdentifier_)) {
                        bounds[{station, source}][type].push_back({command->startTime_, command->endTime_});
                    }
                }
            }
        }
        auto converter = eo::createDefaultTimeConverter();
        const auto positions = ss::getApproximateDsnGroundStationPositions();
        for (const auto& station: stations) {
            const Key key = {station, "MESSENGER"};
            if (!positions.count(station) || !original.count(key)) {
                throw std::runtime_error("Missing station or ionosphere table: " + station);
            }
            for (const auto& item: original.at(key)) {
                auto intervals = bounds.at(key).at(item.first);
                std::sort(intervals.begin(), intervals.end());
                for (std::size_t i = 0; i < intervals.size(); ++i) {
                    if (!std::isfinite(intervals[i].first) || !std::isfinite(intervals[i].second) ||
                        intervals[i].second < intervals[i].first ||
                        (i && intervals[i].first <= intervals[i-1].second)) {
                        throw std::runtime_error("Overlapping or invalid calibration intervals");
                    }
                }
                auto reference = std::make_shared<StationReference>(item.second, converter, positions.at(station), intervals);
                references_[key][item.first] = reference;
                corrected_[key][item.first] = std::make_shared<om::TabulatedMediaReferenceCorrectionManager>(
                    std::vector<std::shared_ptr<om::TabulatedMediaReferenceCorrection>>{reference});
            }
        }
    }

    std::shared_ptr<om::LightTimeCorrectionSettings> settings() {
        return std::make_shared<om::TabulatedIonosphericCorrectionSettings>(corrected_, 2295e6, "Earth");
    }

    py::dict evaluate(const std::string& station, double tdb) {
        auto reference = references_.at({station, "MESSENGER"}).at(om::one_way_doppler);
        py::dict result;
        result["utc_seconds_j2000"] = reference->station_utc(tdb);
        result["reference_correction_m"] = reference->evaluate_tdb(tdb);
        result["station_position_m"] = reference->position_;
        return result;
    }

    py::dict stats() {
        std::size_t calls = 0, snaps = 0;
        double max_snap = 0;
        for (const auto& station: references_) {
            for (const auto& item: station.second) {
                calls += item.second->calls_;
                snaps += item.second->snaps_;
                max_snap = std::max(max_snap, item.second->max_snap_);
            }
        }
        py::dict result;
        result["reference_calls"] = calls;
        result["roundoff_endpoint_snaps"] = snaps;
        result["maximum_snap_seconds"] = max_snap;
        return result;
    }

private:
    om::AtmosphericCorrectionPerStationAndSpacecraftType corrected_;
    std::map<Key, std::map<om::ObservableType, std::shared_ptr<StationReference>>> references_;
};

PYBIND11_MODULE(messenger_media_time, module) {
    py::module_::import("tudatpy.kernel");
    module.def("covered_epoch", &covered_epoch);
    py::class_<IonosphereTable>(module, "IonosphereTable")
        .def(py::init<const std::vector<std::string>&, const std::vector<std::string>&>())
        .def("settings", &IonosphereTable::settings)
        .def("evaluate", &IonosphereTable::evaluate)
        .def("stats", &IonosphereTable::stats);
}

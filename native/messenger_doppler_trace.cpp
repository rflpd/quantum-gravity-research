#include <pybind11/pybind11.h>
#include <pybind11/stl.h>
#include <pybind11/eigen.h>
#include <iomanip>
#include <sstream>
#include "tudat/astro/observation_models/dsnNWayAveragedDopplerObservationModel.h"
#include "tudat/astro/observation_models/observationSimulator.h"
#include "tudat/simulation/estimation_setup/singleObservationSet.h"

namespace py = pybind11;
namespace om = tudat::observation_models;

template<typename T> std::string exact_number(T value) {
    std::ostringstream stream;
    stream << std::setprecision(std::numeric_limits<T>::max_digits10) << value;
    return stream.str();
}

template<typename S, typename T>
py::dict trace_typed(py::object simulator, py::object observation_set, std::size_t index) {
    auto base = simulator.cast<std::shared_ptr<om::ObservationSimulatorBase<S, T>>>();
    auto set = observation_set.cast<std::shared_ptr<om::SingleObservationSet<S, T>>>();
    auto sim = std::dynamic_pointer_cast<om::ObservationSimulator<1, S, T>>(base);
    if (!sim) throw std::runtime_error("Expected scalar observation simulator");
    auto model = std::dynamic_pointer_cast<om::DsnNWayAveragedDopplerObservationModel<S, T>>(
        sim->getObservationModel(set->getLinkEnds().linkEnds_));
    if (!model) throw std::runtime_error("Expected DSN averaged Doppler model");
    const auto epoch = set->getObservationTimesReference().at(index);
    std::vector<double> times;
    std::vector<Eigen::Vector6d> states;
    auto observation = model->computeObservationsWithLinkEndData(
        epoch, set->getReferenceLinkEnd(), times, states, set->getAncilliarySettings());
    py::dict result;
    result["observation_hz"] = exact_number(observation(0));
    result["scalar_digits"] = std::numeric_limits<S>::digits;
    result["link_times_tdb_seconds_j2000"] = times;
    result["integration_seconds"] = set->getAncilliarySettings()->getAncilliaryDoubleData(om::doppler_integration_time);
    for (int endpoint = 0; endpoint < 2; ++endpoint) {
        auto range = endpoint ? model->getArcEndObservationModel() : model->getArcStartObservationModel();
        auto calculator = range->getMultiLegLightTimeCalculator();
        py::dict values;
        values["ideal_seconds"] = exact_number(calculator->getTotalIdealLightTime());
        values["correction_seconds"] = exact_number(calculator->getTotalLightTimeCorrections());
        py::list legs;
        for (const auto& leg: calculator->getLightTimeCalculators()) {
            py::dict data;
            const auto ideal = leg->getCurrentIdealLightTime();
            const auto correction = leg->getCurrentLightTimeCorrection();
            data["ideal_seconds"] = exact_number(ideal);
            data["correction_seconds"] = exact_number(correction);
            data["sum_seconds"] = exact_number(S(ideal + correction));
            legs.append(data);
        }
        values["legs"] = legs;
        result[endpoint ? "end" : "start"] = values;
    }
    return result;
}

py::dict trace(py::object simulator, py::object observation_set, std::size_t index) {
    try { return trace_typed<double, tudat::Time>(simulator, observation_set, index); } catch (const py::cast_error&) {}
    try { return trace_typed<long double, tudat::Time>(simulator, observation_set, index); } catch (const py::cast_error&) {}
    try { return trace_typed<double, double>(simulator, observation_set, index); } catch (const py::cast_error&) {}
    return trace_typed<long double, double>(simulator, observation_set, index);
}

PYBIND11_MODULE(messenger_doppler_trace, module) {
    py::module_::import("tudatpy.kernel");
    module.def("trace", &trace);
}

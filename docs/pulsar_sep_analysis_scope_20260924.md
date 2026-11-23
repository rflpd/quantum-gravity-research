# Published analysis-input acquisition

Previous batch made progress by identifying missing run-specific inputs.
Acquire only Analysis.tar.bz2 from pinned Zenodo13899771 metadata:
247273012bytes, MD5 872aa3d26b06cd0d3e34cb5f954fa75b. One connection,
30s request timeout,600s download wall limit,256MiB network cap and100GiB
free reserve. Preserve partial file and receipt on failure; no automatic retry.

Inventory the compressed tar without filesystem extraction or executing any
code/pickle/notebook. Bound expanded members to8GiB,100000 entries. Retain
small readme/parameter/shell text copies only,<=10MiB total and64KiB/member,
under generated numeric names in a derived inspection directory. Record
original member names and hashes. These are text evidence, not executable
files. Do not treat link targets as readable members.

Locate Planet/PL3/SEP initial/fitted parameters, timing-runtime references,
likelihood/reference residuals and prior/optimizer configuration. Establish
what a baseline replay still needs before installing or running anything.
No physics fit, reanalysis, anomaly claim or author-code execution this batch.

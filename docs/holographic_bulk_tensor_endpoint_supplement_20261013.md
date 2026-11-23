# Uniform raw-action supplement protocol

After the sourced trace report, independently test the synthesized
gravitational (not net DN) finite endpoint on four uniform probes
a=s^n exp(-3s), n=1,2,3,4, wall=0.04. Use60 decimal digits and
epsilon=1e-10. Directly integrate the raw gravitational derivative kernel

    a'(s)/(8pi)*[1/s^3-1/((wall+s)*s^2)].

Subtract a1/(16pi epsilon^2)+(a2-a1/wall)/(8pi epsilon)
+c2*log(1/epsilon)/(2pi), with
c2=a3/8-a2/(4wall)+a1/(4wall^2). Predict agreement within absolute2e-7
with independently calculated canonical stress finite part minus

    Kg=a3/(48pi)-a2/(16pi wall)+a1/(8pi wall^2).

The n=4 case has zero local jets but a nonzero bulk integral. This
supplement tests uniform raw-action finite subtraction, not the full
nonuniform weak limit or physical source/reference action. Retain any
failure and do not relax the threshold after execution.

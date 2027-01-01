import Std

/-!
For the two printed matrices, consider arbitrary integer momentum and winding
labels. At numerator 316 (squared mass in units of 1/288), allow any
nonnegative spectator and oscillator costs in units of 144 and 288.
Require the labels to be perpendicular if both costs vanish. No plus
label survives, although one would pass the mass test alone. An explicit
minus label survives. The string mass formula, identification of the
matrices, and the conversion from labels to physical states are external.
-/
namespace Einstein.TorusPair

def Q (a b c d : Int) : Int :=
  (3*a+b+c+d)^2 + 2*(-a+3*b-c+d)^2 + 3*(-a+b+3*c-d)^2 + 6*(-a-b+c+3*d)^2

def T (a b c d : Int) : Int :=
  6*(3*a+b+c+d)^2 + 3*(-a+3*b-c+d)^2 + 2*(-a+b+3*c-d)^2 + (-a-b+c+3*d)^2

def dot (a b c d e f g h : Int) : Int := a*e + b*f + c*g + d*h

private theorem sq (x : Int) : 0 ≤ x*x := by
  rw [← Int.natAbs_mul_self]
  omega

private theorem bounds (a b c d : Int) :
    12*(a*a+b*b+c*c+d*d) ≤ Q a b c d ∧
    12*(a*a+b*b+c*c+d*d) ≤ T a b c d := by
  let u := 3*a+b+c+d
  let v := -a+3*b-c+d
  let w := -a+b+3*c-d
  let z := -a-b+c+3*d
  have h : 12*(a*a+b*b+c*c+d*d) = u*u+v*v+w*w+z*z := by
    unfold u v w z
    grind
  have hq : Q a b c d = u*u+2*(v*v)+3*(w*w)+6*(z*z) := by
    unfold Q u v w z
    grind
  have ht : T a b c d = 6*(u*u)+3*(v*v)+2*(w*w)+z*z := by
    unfold T u v w z
    grind
  rw [h, hq, ht]
  have := sq u
  have := sq v
  have := sq w
  have := sq z
  omega

private theorem interval (x t : Int) (h : x*x < t*t) (ht : 0 ≤ t) :
    -t < x ∧ x < t := by
  constructor
  · by_cases hx : x ≤ -t
    case neg => omega
    have b := Int.mul_self_le_mul_self (b := -x) ht (by omega)
    rw [Int.neg_mul_neg] at b
    omega
  · by_cases hx : t ≤ x
    case neg => omega
    have := Int.mul_self_le_mul_self ht hx
    omega

private def small : List Int := [-1, 0, 1]
private def medium : List Int := [-2, -1, 0, 1, 2]

private theorem smallMem (x : Int) (h : x*x ≤ 3) : x ∈ small := by
  have := interval x 2 (by omega) (by decide)
  simp [small]
  omega

private theorem mediumMem (x : Int) (h : x*x ≤ 4) : x ∈ medium := by
  have := interval x 3 (by omega) (by decide)
  simp [medium]
  omega

set_option maxHeartbeats 3000000 in
private theorem windTable :
    ∀ e ∈ small, ∀ f ∈ small, ∀ g ∈ small, ∀ h ∈ small,
    T e f g h ≤ 39 → T e f g h % 3 = 2 →
      T e f g h = 20 ∧ e = 0 ∧ f = 0 ∧ g = 0 ∧ (h = 1 ∨ h = -1) := by
  decide +kernel

set_option maxHeartbeats 3000000 in
private theorem momentumTable :
    ∀ a ∈ medium, ∀ b ∈ medium, ∀ c ∈ medium, Q a b c 0 ≠ 52 := by
  decide +kernel

theorem excluded (a b c d e f g h j n : Int) (hj : 0 ≤ j) (hn : 0 ≤ n)
    (level : j = 0 → n = 0 → dot a b c d e f g h = 0) :
    3*Q a b c d + 8*T e f g h + 144*j + 288*n ≠ 316 := by
  intro mass
  have hq := (bounds a b c d).1
  have ht := (bounds e f g h).2
  have := sq a
  have := sq b
  have := sq c
  have := sq d
  have := sq e
  have := sq f
  have := sq g
  have := sq h
  obtain ⟨tw, he, hf, hg, hh⟩ := windTable e (smallMem e (by omega))
    f (smallMem f (by omega)) g (smallMem g (by omega)) h (smallMem h (by omega))
    (by omega) (by omega)
  have j0 : j = 0 := by
    by_cases p : j = 0
    · exact p
    have ha := interval a 1 (by omega) (by decide)
    have hb := interval b 1 (by omega) (by decide)
    have hc := interval c 1 (by omega) (by decide)
    have hd := interval d 1 (by omega) (by decide)
    have : Q a b c d = 0 := by
      rw [show a=0 by omega, show b=0 by omega, show c=0 by omega, show d=0 by omega]
      decide
    omega
  have hd : d = 0 := by
    have hh' := level j0 (by omega)
    rcases hh with u | u <;> simp [dot, he, hf, hg, u] at hh' <;> omega
  have goal := momentumTable a (mediumMem a (by omega)) b (mediumMem b (by omega))
    c (mediumMem c (by omega))
  rw [← hd] at goal
  omega

def Qminus (a b c d : Int) : Int :=
  (-3*a+b+c+d)^2 + 2*(-a-3*b-c+d)^2 + 3*(-a+b-3*c-d)^2 + 6*(-a-b+c-3*d)^2

def Tminus (a b c d : Int) : Int :=
  6*(-3*a+b+c+d)^2 + 3*(-a-3*b-c+d)^2 + 2*(-a+b-3*c-d)^2 + (-a-b+c-3*d)^2

theorem present :
    3*Qminus 1 0 (-1) 0 + 8*Tminus 0 0 0 1 = 316 ∧
    dot 1 0 (-1) 0 0 0 0 1 = 0 := by decide

theorem unpaired :
    3*Q 1 0 0 1 + 8*T 0 0 0 1 = 316 ∧
    dot 1 0 0 1 0 0 0 1 ≠ 0 := by decide

end Einstein.TorusPair

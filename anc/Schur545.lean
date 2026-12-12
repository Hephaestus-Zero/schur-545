/-
Strong Schur 6-coloring of [1, 545]. The six exact integer masks
encode the digits of the ASCII word, numbering positions from 1.
Word SHA-256 71267cc6cd7dc2faa3fb641ea6339fa4936ad3c8876781df8dbe5e9586da4725
-/
namespace AstraSchur545

/-- Strong Schur 6-coloring predicate on `{1, ..., N}` (explicitly includes `x = y`). -/
def IsStrongSchur6 (N : Nat) (f : Nat → Nat) : Prop :=
  (∀ x, 1 ≤ x → x ≤ N → f x < 6) ∧
  (∀ x y, 1 ≤ x → 1 ≤ y → x + y ≤ N → f x = f y → f (x + y) ≠ f x)

/-- Coloring decoded from 6 bitmasks (bit `x` set in `m_c` means `x` has color `c`). -/
def colorOf (m0 m1 m2 m3 m4 m5 : Nat) (x : Nat) : Nat :=
  if m0.testBit x then 0
  else if m1.testBit x then 1
  else if m2.testBit x then 2
  else if m3.testBit x then 3
  else if m4.testBit x then 4
  else if m5.testBit x then 5
  else 6

def maskOf (m0 m1 m2 m3 m4 m5 : Nat) : Nat → Nat
  | 0 => m0
  | 1 => m1
  | 2 => m2
  | 3 => m3
  | 4 => m4
  | _ => m5

theorem colorOf_imp_testBit (m0 m1 m2 m3 m4 m5 x c : Nat)
    (hc : c < 6) (h : colorOf m0 m1 m2 m3 m4 m5 x = c) :
    (maskOf m0 m1 m2 m3 m4 m5 c).testBit x = true := by
  unfold colorOf at h
  split at h
  · subst h; simpa [maskOf]
  · split at h
    · subst h; simpa [maskOf]
    · split at h
      · subst h; simpa [maskOf]
      · split at h
        · subst h; simpa [maskOf]
        · split at h
          · subst h; simpa [maskOf]
          · split at h
            · subst h; simpa [maskOf]
            · omega

theorem union_testBit_imp_lt6 (m0 m1 m2 m3 m4 m5 x : Nat)
    (h : (m0 ||| m1 ||| m2 ||| m3 ||| m4 ||| m5).testBit x = true) :
    colorOf m0 m1 m2 m3 m4 m5 x < 6 := by
  simp only [Nat.testBit_or, Bool.or_eq_true] at h
  unfold colorOf
  split
  · decide
  · split
    · decide
    · split
      · decide
      · split
        · decide
        · split
          · decide
          · split
            · decide
            · rcases h with (((((h0 | h1) | h2) | h3) | h4) | h5) <;> contradiction

/-- Structurally-recursive `O(log N)` checker of `p x = true` on `[lo, lo + 2^d)`. -/
def checkPow2 (p : Nat → Bool) : Nat → Nat → Bool
  | 0, lo => p lo
  | d + 1, lo => checkPow2 p d lo && checkPow2 p d (lo + 2 ^ d)

theorem checkPow2_sound (p : Nat → Bool) :
    ∀ d lo x, checkPow2 p d lo = true → lo ≤ x → x < lo + 2 ^ d → p x = true := by
  intro d
  induction d with
  | zero =>
    intro lo x hchk hlo hhi
    have hx : x = lo := by omega
    subst hx
    exact hchk
  | succ d ih =>
    intro lo x hchk hlo hhi
    simp only [checkPow2, Bool.and_eq_true] at hchk
    have hpow : 2 ^ (d + 1) = 2 ^ d + 2 ^ d := by omega
    by_cases hx : x < lo + 2 ^ d
    · exact ih lo x hchk.1 hlo hx
    · exact ih (lo + 2 ^ d) x hchk.2 (by omega) (by omega)

/-- Bitmask sum-free predicate at shift `x`: if `x ∈ m`, then `(m <<< x) &&& m = 0`. -/
def sumFreeAt (N m x : Nat) : Bool :=
  if x ≤ N then
    if m.testBit x then ((m <<< x) &&& m) == 0 else true
  else true

theorem shift_and_zero_imp_sumfree (m x y : Nat)
    (h0 : ((m <<< x) &&& m) = 0)
    (hmy : m.testBit y = true) :
    m.testBit (x + y) = false := by
  have hbit : (((m <<< x) &&& m).testBit (x + y)) = false := by
    rw [h0]; simp
  rw [Nat.testBit_and, Nat.testBit_shiftLeft] at hbit
  have hge : x ≤ x + y := Nat.le_add_right x y
  have hsub : x + y - x = y := Nat.add_sub_cancel_left x y
  simp [hge, hsub, hmy] at hbit
  exact hbit

/-- Full boolean reflection check for 6 bitmasks on `{1, ..., N}` (valid for any `N < 1024`). -/
def verifySchur6 (N m0 m1 m2 m3 m4 m5 : Nat) : Bool :=
  let u := m0 ||| m1 ||| m2 ||| m3 ||| m4 ||| m5
  checkPow2 (fun x => if x ≤ N then u.testBit x else true) 10 1 &&
  checkPow2 (sumFreeAt N m0) 10 1 &&
  checkPow2 (sumFreeAt N m1) 10 1 &&
  checkPow2 (sumFreeAt N m2) 10 1 &&
  checkPow2 (sumFreeAt N m3) 10 1 &&
  checkPow2 (sumFreeAt N m4) 10 1 &&
  checkPow2 (sumFreeAt N m5) 10 1

theorem verifySchur6_sound (N m0 m1 m2 m3 m4 m5 : Nat) (hN : N < 1024)
    (h : verifySchur6 N m0 m1 m2 m3 m4 m5 = true) :
    IsStrongSchur6 N (colorOf m0 m1 m2 m3 m4 m5) := by
  simp only [verifySchur6, Bool.and_eq_true] at h
  obtain ⟨⟨⟨⟨⟨⟨hcov, h0⟩, h1⟩, h2⟩, h3⟩, h4⟩, h5⟩ := h
  constructor
  · intro x hx1 hxN
    have hu := checkPow2_sound _ 10 1 x hcov hx1 (by omega)
    simp only [hxN, ↓reduceIte] at hu
    exact union_testBit_imp_lt6 m0 m1 m2 m3 m4 m5 x hu
  · intro x y hx1 hy1 hxy hfx_eq hfz_eq
    have hxN : x ≤ N := by omega
    have hu := checkPow2_sound _ 10 1 x hcov hx1 (by omega)
    simp only [hxN, ↓reduceIte] at hu
    have hlt : colorOf m0 m1 m2 m3 m4 m5 x < 6 :=
      union_testBit_imp_lt6 m0 m1 m2 m3 m4 m5 x hu
    have hmx : (maskOf m0 m1 m2 m3 m4 m5 (colorOf m0 m1 m2 m3 m4 m5 x)).testBit x = true :=
      colorOf_imp_testBit m0 m1 m2 m3 m4 m5 x _ hlt rfl
    have hmy : (maskOf m0 m1 m2 m3 m4 m5 (colorOf m0 m1 m2 m3 m4 m5 x)).testBit y = true :=
      colorOf_imp_testBit m0 m1 m2 m3 m4 m5 y _ hlt hfx_eq.symm
    have hmz : (maskOf m0 m1 m2 m3 m4 m5 (colorOf m0 m1 m2 m3 m4 m5 x)).testBit (x + y) = true :=
      colorOf_imp_testBit m0 m1 m2 m3 m4 m5 (x + y) _ hlt hfz_eq
    have hchk : checkPow2 (sumFreeAt N (maskOf m0 m1 m2 m3 m4 m5 (colorOf m0 m1 m2 m3 m4 m5 x))) 10 1 = true := by
      generalize hc : colorOf m0 m1 m2 m3 m4 m5 x = c at hlt
      match c, hlt with
      | 0, _ => exact h0
      | 1, _ => exact h1
      | 2, _ => exact h2
      | 3, _ => exact h3
      | 4, _ => exact h4
      | 5, _ => exact h5
    have hsf := checkPow2_sound _ 10 1 x hchk hx1 (by omega)
    unfold sumFreeAt at hsf
    simp only [hxN, hmx, ↓reduceIte, beq_iff_eq] at hsf
    have hfalse := shift_and_zero_imp_sumfree _ x y hsf hmy
    rw [hfalse] at hmz
    contradiction

def certM0 : Nat := 153441224591053796062279874029667899852746371206877661223348701142556886260719865535198104503739814671042446846723449758365596436447641542096689232399305741709615784
def certM1 : Nat := 57712628963925001279952783661800721662976566594385905834007000470828844576211496567530956114396931343494362847796913989000171905815158095698287959317868205614057476
def certM2 : Nat := 4613144139788528136310989173323137152428223185365938357700737076667827958024846812889396403340054328687367738017180001965566148664196659019658248279583175802880
def certM3 : Nat := 3599131089278888834862113254814915234788962637529108344911175710865884219060861830404862062781742912855352333960583185464573292463484612431306125361463762482102336
def certM4 : Nat := 14452760783266506630448434860467256482955029463259280682614458441877537975371795648429784609598223785703322441812781568839076344462646688163161187068911055703904272
def certM5 : Nat := 1134027708947673464220054797598154803509134331820809591519648814520263271058134531958286441599159118651778786404524148636879676703713009028771814864468040697414914

def coloring : Nat → Nat :=
  colorOf certM0 certM1 certM2 certM3 certM4 certM5

theorem schur6_ge_545 : IsStrongSchur6 545 coloring :=
  verifySchur6_sound 545 certM0 certM1 certM2 certM3 certM4 certM5 (by decide) (by decide)

theorem restrict (t : Nat) (ht : t ≤ 545) : IsStrongSchur6 t coloring := by
  have h := schur6_ge_545
  exact ⟨fun x hx hx' => h.1 x hx (Nat.le_trans hx' ht),
         fun x y hx hy hxy => h.2 x y hx hy (Nat.le_trans hxy ht)⟩

theorem exists_strong_coloring : ∃ f, IsStrongSchur6 545 f :=
  ⟨coloring, schur6_ge_545⟩

theorem schur6_ge_539 : IsStrongSchur6 539 coloring :=
  restrict 539 (by decide)

theorem schur6_ge_540 : IsStrongSchur6 540 coloring :=
  restrict 540 (by decide)

end AstraSchur545

#print axioms AstraSchur545.schur6_ge_545
#print axioms AstraSchur545.exists_strong_coloring

namespace SchurTransfer
open AstraSchur545

def Strong (k n : Nat) (f : Nat → Nat) : Prop :=
  (∀ x, 1 ≤ x → x ≤ n → f x < k) ∧
  (∀ x y, 1 ≤ x → 1 ≤ y → x + y ≤ n → f x = f y → f (x + y) ≠ f x)

theorem main6 : Strong 6 545 coloring := schur6_ge_545

/-- Each unordered edge has a unique increasing presentation. -/
def NoMonoTriangle (k vertices : Nat) (g : Nat → Nat → Nat) : Prop :=
  (∀ i j, i < j → j < vertices → g i j < k) ∧
  (∀ i j l, i < j → j < l → l < vertices → g i j = g j l → g i l ≠ g i j)

theorem ramsey6_ge_547 : ∃ g, NoMonoTriangle 6 546 g := by
  refine ⟨fun i j => coloring (j-i), ?_, ?_⟩
  · intro i j hij hj
    exact main6.1 _ (by omega) (by omega)
  · intro i j l hij hjl hl h
    have ht := main6.2 (j-i) (l-j) (by omega) (by omega) (by omega) h
    rwa [show j-i+(l-j)=l-i by omega] at ht

end SchurTransfer

#print axioms SchurTransfer.ramsey6_ge_547

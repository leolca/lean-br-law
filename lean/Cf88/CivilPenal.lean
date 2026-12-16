/-
  Camada B: Formalização de Regras do Código Civil (Sucessões) e Código Penal (Art. 75).
-/

namespace Cf88.CivilPenal

/-! ### 1. Código Civil — Sucessões (arts. 1.832 e 1.846) -/

def ccLegitimaPorCento : Nat := 50   -- art. 1.846
def ccDisponivelPorCento : Nat := 50 -- art. 1.846 / 1.857

theorem cc_legitima_mais_disponivel_100 :
    ccLegitimaPorCento + ccDisponivelPorCento = 100 := by
  decide

/-- Art. 1.832 do CC: concorrência do cônjuge com `n ≥ 1` descendentes comuns.
    Em denominador comum `4 * (n + 1)` ou `4 * n`:
    - Quando `n ≥ 4`, reserva-se 1/4 ao cônjuge (`n` partes de `4 * n`) e 3/4 aos `n` descendentes
      (`3` partes para cada um dos `n` descendentes). -/
theorem cc_art1832_soma_quotas_reserva_um_quarto (n : Nat) (_hn : n ≥ 4) :
    n + n * 3 = 4 * n := by
  omega

/-- Prova que, a partir de 4 descendentes comuns, a reserva mínima de 1/4 do art. 1.832
    é estritamente maior do que a divisão igualitária 1/(n+1): 1/4 > 1/(n+1) ↔ n + 1 > 4. -/
theorem cc_art1832_reserva_protege_conjuge (n : Nat) (hn : n ≥ 4) :
    4 * 1 < 1 * (n + 1) := by
  omega

/-! ### 2. Código Penal — Limite Máximo de Cumprimento de Pena (art. 75, Lei nº 13.964/2019) -/

def cpTetoPenaMeses : Nat := 480 -- 40 anos

def penaCumpridaMeses (somaPenasMeses : Nat) : Nat :=
  min somaPenasMeses cpTetoPenaMeses

theorem cp_art75_respeita_teto (soma : Nat) :
    penaCumpridaMeses soma ≤ cpTetoPenaMeses := by
  unfold penaCumpridaMeses cpTetoPenaMeses
  omega

theorem cp_art75_reduz_excesso (soma : Nat) (h : soma > cpTetoPenaMeses) :
    penaCumpridaMeses soma < soma := by
  unfold penaCumpridaMeses cpTetoPenaMeses at *
  omega

end Cf88.CivilPenal

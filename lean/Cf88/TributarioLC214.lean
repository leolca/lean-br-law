/-
  Camada B (Tributário): Formalização de Alíquotas Reduzidas e Transição IBS/CBS (LC nº 214/2025 + EC nº 132/2023).
-/

namespace Cf88.TributarioLC214

/-! ### 1. Regimes de Redução de Alíquota da LC nº 214/2025 (0%, 30%, 60%, 100%) -/

inductive RegimeReducao where
  | padrao       -- 0% de redução (paga 100%)
  | reducao30    -- 30% de redução (paga 70%, ex.: profissões regulamentadas, art. 127)
  | reducao60    -- 60% de redução (paga 40%, ex.: saúde, educação, arts. 128+)
  | aliquotaZero -- 100% de redução (paga 0%, ex.: Cesta Básica Nacional, art. 125)
  deriving DecidableEq, Repr

def fatorPagarPorCento : RegimeReducao → Nat
  | .padrao       => 100
  | .reducao30    => 70
  | .reducao60    => 40
  | .aliquotaZero => 0

theorem lc214_ordenacao_regimes :
    fatorPagarPorCento .aliquotaZero < fatorPagarPorCento .reducao60 ∧
    fatorPagarPorCento .reducao60 < fatorPagarPorCento .reducao30 ∧
    fatorPagarPorCento .reducao30 < fatorPagarPorCento .padrao := by
  decide

theorem lc214_fator_dentro_de_limites (r : RegimeReducao) :
    fatorPagarPorCento r ≤ 100 := by
  cases r <;> decide

/-! ### 2. Alíquotas-Teste de 2026 (art. 125 do ADCT + LC nº 214/2025) -/

def cbs2026Decimos : Nat := 9  -- 0,9%
def ibs2026Decimos : Nat := 1  -- 0,1%

theorem lc214_aliquota_teste_2026_soma_1_por_cento :
    cbs2026Decimos + ibs2026Decimos = 10 := by
  decide

/-! ### 3. Invariante da Transição IBS vs. ICMS/ISS (2029–2033) -/

/-- Percentual de entrada do IBS de 2029 a 2033 (10% em 2029, +10%/ano até 40% em 2032, 100% em 2033). -/
def fatorEntradaIbsPct (ano : Nat) : Nat :=
  if ano < 2029 then 0
  else if ano ≤ 2032 then (ano - 2028) * 10
  else 100

/-- Percentual remanescente de ICMS/ISS de 2029 a 2033 (90% em 2029, -10%/ano até 60% em 2032, 0% em 2033). -/
def fatorRemanescenteIcmsIssPct (ano : Nat) : Nat :=
  if ano < 2029 then 100
  else if ano ≤ 2032 then 100 - (ano - 2028) * 10
  else 0

/-- Teorema da Invariante de Soma Constante (100%):
    Em todo o período de transição (antes, durante 2029–2032 e após 2033), a soma da fração
    do IBS com a fração remanescente de ICMS/ISS é exatamente 100% (sem lacuna nem bitributação). -/
theorem lc214_transicao_soma_sempre_100 (ano : Nat) :
    fatorEntradaIbsPct ano + fatorRemanescenteIcmsIssPct ano = 100 := by
  unfold fatorEntradaIbsPct fatorRemanescenteIcmsIssPct
  repeat (split <;> try omega)

end Cf88.TributarioLC214

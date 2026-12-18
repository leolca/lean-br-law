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

/-! ### 4. Riscos Operacionais na Sujeição Passiva e Creditamento (arts. 24, 26 e 47) -/

def tetoMeiReais : Nat := 81000
def limiteNanoempreendedorReais : Nat := tetoMeiReais / 2 -- 40.500 (art. 26, IV)

theorem lc214_limite_nano_40500 : limiteNanoempreendedorReais = 40500 := by
  decide

/-- Para motoristas/entregadores por aplicativo (art. 26, § 10, LC 227/2026),
    considera-se 25% do valor bruto; logo, o limite bruto efetivo anual é < 162.000. -/
theorem lc214_limite_bruto_app_162000 :
    161999 / 4 < limiteNanoempreendedorReais ∧ ¬(162000 / 4 < limiteNanoempreendedorReais) := by
  decide

/-- Modelo condicional do cruzamento art. 24, I × art. 26, IV:
    Quando o prestador pessoa física (não-MEI) atinge receita ≥ 40.500 e não emite
    documento fiscal idôneo, ativa-se a hipótese literal de responsabilidade solidária do tomador. -/
def tomadorSolidarioArt24I (receitaAnual : Nat) (aderiuMei : Bool) (temDocFiscalIdoneo : Bool) : Bool :=
  let ehNano := (receitaAnual < limiteNanoempreendedorReais) && !aderiuMei
  let prestadorContribuinte := !ehNano
  prestadorContribuinte && !temDocFiscalIdoneo

theorem lc214_risco_solidario_tomador_sem_nota
    (receitaAnual : Nat) (h_acima : receitaAnual ≥ limiteNanoempreendedorReais) :
    tomadorSolidarioArt24I receitaAnual false false = true := by
  unfold tomadorSolidarioArt24I
  have hnot : ¬(receitaAnual < limiteNanoempreendedorReais) := by omega
  simp [hnot]

/-- Modelo do art. 47, caput e § 6º: crédito condicionado à extinção do débito (art. 27)
    e sujeito a estorno em caso de perecimento, roubo, furto ou extravio. -/
def creditoLiquidoArt47 (debitoExtintoPeloFornecedor : Bool) (bemFurtadoOuPerecido : Bool) (valor : Nat) : Nat :=
  if debitoExtintoPeloFornecedor && !bemFurtadoOuPerecido then valor else 0

theorem lc214_credito_zero_se_inadimplente (bemFurtado : Bool) (v : Nat) :
    creditoLiquidoArt47 false bemFurtado v = 0 := by
  simp [creditoLiquidoArt47]

theorem lc214_credito_zero_se_furto_roubo (debitoExtinto : Bool) (v : Nat) :
    creditoLiquidoArt47 debitoExtinto true v = 0 := by
  simp [creditoLiquidoArt47]

end Cf88.TributarioLC214

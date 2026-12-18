/-
  Camada B (Previdenciário): Formalização das Regras de Transição da EC nº 103/2019 (RGPS)
  Arts. 15 (Pontos), 16 (Idade Mínima Progressiva), 18 (Idade) e 26 (Cálculo do Benefício).
-/

namespace Cf88.PrevidenciaEC103

inductive Sexo where
  | mulher
  | homem
  deriving DecidableEq, Repr

/-- Pontuação mínima exigida no art. 15 (em 2019: 86M / 96H; +1/ano até 100M / 105H). -/
def pontosExigidos (s : Sexo) (ano : Nat) : Nat :=
  let delta := if ano ≤ 2019 then 0 else ano - 2019
  match s with
  | .mulher => min 100 (86 + delta)
  | .homem  => min 105 (96 + delta)

/-- Idade mínima progressiva do art. 16 em MESES (2019: 56a=672m M, 61a=732m H; +6m/ano até 62a=744m M, 65a=780m H). -/
def idadeProgressivaMeses (s : Sexo) (ano : Nat) : Nat :=
  let delta := if ano ≤ 2019 then 0 else ano - 2019
  match s with
  | .mulher => min 744 (672 + 6 * delta)
  | .homem  => min 780 (732 + 6 * delta)

/-- Tempo mínimo de contribuição exigido nos arts. 15 e 16 (30 anos M, 35 anos H). -/
def tcMinimoAnos : Sexo → Nat
  | .mulher => 30
  | .homem  => 35

/-- Coeficiente do art. 26, § 2º e § 5º, em pontos percentuais:
    60% + 2% por ano que exceder 15 anos (mulher) ou 20 anos (homem). -/
def coeficienteArt26 (s : Sexo) (tcAnos : Nat) : Nat :=
  let base := match s with | .mulher => 15 | .homem => 20
  if tcAnos ≤ base then 60 else 60 + 2 * (tcAnos - base)

/-- Teorema 1: No tempo mínimo de contribuição (30M / 35H), o coeficiente do art. 26 é 90%,
    estritamente inferior aos 100% garantidos pelo Pedágio 100% (art. 20 + art. 26, § 3º, I). -/
theorem art26_no_minimo_e_90_menor_que_pedagio100 (s : Sexo) :
    coeficienteArt26 s (tcMinimoAnos s) = 90 ∧ 90 < 100 := by
  cases s <;> decide

/-- Teorema 2: Mulher atinge 100% com 35 anos; homem atinge 100% com 40 anos. -/
theorem art26_tempo_para_100_por_cento :
    coeficienteArt26 .mulher 35 = 100 ∧ coeficienteArt26 .homem 40 = 100 := by
  decide

/-- Teorema 3 (Dominância da Idade Progressiva sobre Pontos em 2026 no tempo mínimo):
    Em 2026, para um segurado com tempo mínimo (30M / 35H), a idade exigida pela regra de
    pontos (63a M = 756m; 68a H = 816m) é estritamente maior que a da idade progressiva
    (59,5a M = 714m; 64,5a H = 774m). -/
theorem em_2026_pontos_exige_mais_idade_que_progressiva_no_minimo (s : Sexo) :
    (pontosExigidos s 2026 - tcMinimoAnos s) * 12 > idadeProgressivaMeses s 2026 := by
  cases s <;> decide

/-- Teorema 4 (Redundância parcial da regra de pontos em 2026 para homens):
    Em 2026 (103 pontos), qualquer homem com 65 anos de idade (teto do art. 18) e menos de
    38 anos de contribuição não atinge os 103 pontos do art. 15, embora já tenha idade
    para a aposentadoria por idade (65a + ≥15a). -/
theorem em_2026_homem_65a_precisa_38_tc_para_pontos (tc : Nat) (h : tc < 38) :
    65 + tc < pontosExigidos .homem 2026 := by
  have hp : pontosExigidos .homem 2026 = 103 := by decide
  omega

/-! ### 2. Regra de Professores (art. 15 § 3º, art. 16 § 2º, art. 20 § 1º) -/

def tcMinimoProfessorAnos : Sexo → Nat
  | .mulher => 25
  | .homem  => 30

/-- Teorema 5 (Penalidade do Professor Homem no art. 26):
    Como o art. 26, § 2º e § 5º, não reduz a base de 20 anos para professores,
    o professor homem que se aposenta com o mínimo de 30 anos pelo art. 15 § 3º ou 16 § 2º
    recebe apenas 80% da média (20 pontos percentuais abaixo do Pedágio 100% do art. 20 § 1º). -/
theorem ec103_professor_homem_minimo_recebe_80_vs_100 :
    coeficienteArt26 .homem (tcMinimoProfessorAnos .homem) = 80 ∧ 80 + 20 = 100 := by
  decide

/-- Já a professora mulher com o mínimo de 25 anos recebe 80% (60 + 2*(25-15) = 80),
    também 20 pontos percentuais abaixo do Pedágio 100%. -/
theorem ec103_professora_mulher_minimo_recebe_80_vs_100 :
    coeficienteArt26 .mulher (tcMinimoProfessorAnos .mulher) = 80 := by
  decide

/-! ### 3. Pedágio 50% (art. 17) vs. Pedágio 100% (art. 20) -/

/-- Tempo total de contribuição adicional em meses no Pedágio 50% (art. 17) vs. 100% (art. 20)
    para um segurado a quem faltavam `f` meses em 13/11/2019 (elegível ao art. 17 se f ≤ 24). -/
def pedagio50Meses (f : Nat) : Nat := f + f / 2
def pedagio100Meses (f : Nat) : Nat := f + f

theorem pedagio50_sempre_menor_ou_igual_pedagio100 (f : Nat) :
    pedagio50Meses f ≤ pedagio100Meses f := by
  unfold pedagio50Meses pedagio100Meses
  omega

theorem pedagio50_estritamente_mais_rapido (f : Nat) (hf : f ≥ 2) :
    pedagio50Meses f < pedagio100Meses f := by
  unfold pedagio50Meses pedagio100Meses
  omega

/-! ### 4. Regra do Descarte de Contribuições (art. 26, § 6º) -/

/-- Prova aritmética geral do descarte (sem divisão real, multiplicação cruzada):
    Se `n ≥ 2` e uma contribuição `x` é estritamente menor que a média atual (`x * n < S`, com `x ≤ S`),
    então a nova média após descartar `x` é estritamente maior: `(S - x) * n > S * (n - 1)`. -/
theorem descarte_aumenta_media (S x n : Nat) (hn : n ≥ 2) (hxs : x ≤ S) (h_menor : x * n < S) :
    (S - x) * n > S * (n - 1) := by
  have h1 : (S - x) * n + x * n = S * n := by
    rw [← Nat.add_mul, Nat.sub_add_cancel hxs]
  have h2 : S * (n - 1) + S = S * n := by
    cases n with
    | zero => omega
    | succ k => simp [Nat.mul_succ]
  omega

/-- Teorema do Cliff do Pedágio 50% (art. 17 da EC nº 103/2019):
    A elegibilidade ao Pedágio 50% exige faltar ≤ 24 meses em 13/11/2019.
    Entre `f = 24` e `f = 25` (+1 mês faltante), o acréscimo mínimo salta de
    36 meses (art. 17) para 50 meses (art. 20, Pedágio 100%), um degrau de +14 meses. -/
def mesesAdicionaisPedagio (f : Nat) : Nat :=
  if f ≤ 24 then pedagio50Meses f else pedagio100Meses f

theorem ec103_cliff_pedagio50 :
    mesesAdicionaisPedagio 24 = 36 ∧
    mesesAdicionaisPedagio 25 = 50 ∧
    mesesAdicionaisPedagio 25 - mesesAdicionaisPedagio 24 = 14 := by
  decide

end Cf88.PrevidenciaEC103

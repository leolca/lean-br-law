/-
  Camada B: Formalização Quantitativa de Prazos, Penas e Conflitos Normativos (CF/88 × CP × CLT × CC).
-/

namespace Cf88.PrazosPenas

/-! ### 1. Tabela de Prescrição Penal (art. 109 do Código Penal, I a VI) -/

/-- Prazo prescricional em meses (para manter exatidão inteira na redução do art. 115)
    em função da pena máxima cominada em meses. -/
def prescricaoPenalMeses (maxPenaMeses : Nat) : Nat :=
  if maxPenaMeses < 12 then 36         -- VI: 3 anos (< 1 ano)
  else if maxPenaMeses ≤ 24 then 48    -- V:  4 anos (1 a 2 anos)
  else if maxPenaMeses ≤ 48 then 96    -- IV: 8 anos (> 2 a 4 anos)
  else if maxPenaMeses ≤ 96 then 144   -- III: 12 anos (> 4 a 8 anos)
  else if maxPenaMeses ≤ 144 then 192  -- II: 16 anos (> 8 a 12 anos)
  else 240                             -- I: 20 anos (> 12 anos)

/-- O prazo prescricional penal está sempre entre 36 meses (3 anos) e 240 meses (20 anos). -/
theorem cp_prescricao_limites (p : Nat) :
    36 ≤ prescricaoPenalMeses p ∧ prescricaoPenalMeses p ≤ 240 := by
  unfold prescricaoPenalMeses
  repeat (split <;> try omega)

/-- Monotonicidade: pena máxima maior ou igual nunca gera prazo prescricional menor. -/
theorem cp_prescricao_monotona (p1 p2 : Nat) (h : p1 ≤ p2) :
    prescricaoPenalMeses p1 ≤ prescricaoPenalMeses p2 := by
  unfold prescricaoPenalMeses
  repeat (split <;> try omega)

/-- Art. 115 do CP: redução pela metade (menor de 21 ou maior de 70) gera prazos exatos em meses
    (mínimo 18 meses = 1,5 ano; máximo 120 meses = 10 anos). -/
theorem cp_prescricao_reduzida_art115 (p : Nat) :
    18 ≤ prescricaoPenalMeses p / 2 ∧ prescricaoPenalMeses p / 2 ≤ 120 := by
  have h := cp_prescricao_limites p
  omega

/-- Partição exata da imagem do art. 109: todo prazo pertence exclusivamente a uma das 6 faixas. -/
theorem cp_prescricao_particao_exata (p : Nat) :
    prescricaoPenalMeses p = 36 ∨ prescricaoPenalMeses p = 48 ∨
    prescricaoPenalMeses p = 96 ∨ prescricaoPenalMeses p = 144 ∨
    prescricaoPenalMeses p = 192 ∨ prescricaoPenalMeses p = 240 := by
  unfold prescricaoPenalMeses
  repeat (split <;> simp_all)

/-- Degrau discreto na fronteira de 4 anos (48 meses -> 96m vs. 49 meses -> 144m). -/
theorem cp_prescricao_cliff_4anos :
    prescricaoPenalMeses 48 = 96 ∧ prescricaoPenalMeses 49 = 144 := by
  decide

/-! ### 2. Parâmetros Quantitativos Temporais (EC nº 141/2026) e Comparação Condicionada (CLT 1943 × CF/88) -/

/-- Fases temporais da jornada máxima semanal no art. 7º, XIII, da CF/88
    após a Emenda Constitucional nº 141, de 16 de outubro de 2026:
    44h (regime anterior) → 42h (transição inicial) → 40h (regime pleno). -/
inductive FaseJornadaEC141 where
  | anteriorEC141
  | transicao42h
  | plena40h
  deriving DecidableEq, Repr

def cfJornadaMaxSemanal : FaseJornadaEC141 → Nat
  | .anteriorEC141 => 44
  | .transicao42h  => 42
  | .plena40h      => 40

def cfAvisoPrevioMinDias : Nat := 30       -- art. 7º, XXI, CF/88
def cfHoraExtraMinPct : Nat := 50          -- art. 7º, XVI, CF/88

def cltArt487IncIDias : Nat := 8           -- art. 487, I, CLT
def cltArt234ParUnicoPct : Nat := 25       -- art. 234, parágrafo único, CLT
def cltArt413IncIHoras : Nat := 48         -- art. 413, I, CLT (prorrogação/compensação do menor)

/-- Prova condicionada à premissa numérica: o parâmetro literal do art. 487, I, da CLT (8 dias)
    é inferior ao piso do art. 7º, XXI, da CF/88 (30 dias). -/
theorem clt_art487_incompativel_cf :
    ¬(cltArt487IncIDias ≥ cfAvisoPrevioMinDias) := by
  decide

/-- Prova condicionada à premissa numérica: o adicional literal de 25% do art. 234, parágrafo único,
    da CLT é inferior ao mínimo de 50% do art. 7º, XVI, da CF/88. -/
theorem clt_art234_incompativel_cf :
    ¬(cltArt234ParUnicoPct ≥ cfHoraExtraMinPct) := by
  decide

/-- Prova temporal: o parâmetro literal de 48h semanais do art. 413, I, da CLT excede
    o teto constitucional em todas as fases da EC nº 141/2026 (44h, 42h e 40h).
    Nota jurídica: a aplicabilidade efetiva depende da análise da compensação especial do menor. -/
theorem clt_art413_excede_teto_todas_fases (f : FaseJornadaEC141) :
    ¬(cltArt413IncIHoras ≤ cfJornadaMaxSemanal f) := by
  cases f <;> decide

/-! ### 3. Prescrição Trabalhista (art. 7º, XXIX, CF/88) vs. Regra Geral Civil (art. 205, CC/2002) -/

def cfPrescricaoTrabBienal : Nat := 2
def cfPrescricaoTrabQuinquenal : Nat := 5
def ccPrescricaoGeralAnos : Nat := 10

theorem prescricao_trabalhista_menor_que_civil :
    cfPrescricaoTrabBienal < cfPrescricaoTrabQuinquenal ∧
    cfPrescricaoTrabQuinquenal < ccPrescricaoGeralAnos := by
  decide

end Cf88.PrazosPenas

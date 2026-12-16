/-
  Formalização de Regras Quantitativas de Transição no ADCT e CF/88:
  1. Novo Fundeb: art. 212-A, V, da CF/88 + art. 60 do ADCT (EC nº 108/2020)
  2. Transição do IBS: art. 131, § 1º, do ADCT (EC nº 132/2023)
-/

namespace Cf88.AdctTransicao

/-! ### 1. Novo Fundeb (art. 212-A, V, CF/88 e art. 60, ADCT) -/

/-- Parcelas do art. 212-A, V, em décimos de ponto percentual (para aritmética exata em Nat). -/
def fundebVAAF_decimos : Nat := 100   -- 10,0% (alínea a)
def fundebVAAT_decimos : Nat := 105   -- 10,5% (alínea b)
def fundebVAAR_decimos : Nat := 25    --  2,5% (alínea c)
def fundebTotalCF_decimos : Nat := 230 -- 23,0% (caput do inciso V)

theorem fundeb_parcelas_somam_23_por_cento :
    fundebVAAF_decimos + fundebVAAT_decimos + fundebVAAR_decimos = fundebTotalCF_decimos := by
  decide

/-- Cronograma progressivo do art. 60, I a VI, do ADCT (em décimos de ponto percentual). -/
def fundebAdctCronograma (ano : Nat) : Nat :=
  match ano with
  | 1 => 120 -- 12%
  | 2 => 150 -- 15%
  | 3 => 170 -- 17%
  | 4 => 190 -- 19%
  | 5 => 210 -- 21%
  | 6 => 230 -- 23%
  | _ => 230

theorem fundeb_adct_estritamente_crescente :
    fundebAdctCronograma 1 < fundebAdctCronograma 2 ∧
    fundebAdctCronograma 2 < fundebAdctCronograma 3 ∧
    fundebAdctCronograma 3 < fundebAdctCronograma 4 ∧
    fundebAdctCronograma 4 < fundebAdctCronograma 5 ∧
    fundebAdctCronograma 5 < fundebAdctCronograma 6 := by
  decide

theorem fundeb_adct_converge_para_cf :
    fundebAdctCronograma 6 = fundebTotalCF_decimos := by
  decide

/-! ### 2. Transição da Retenção do IBS (art. 131, § 1º, do ADCT — EC nº 132/2023) -/

/-- Percentual retido do produto da arrecadação do IBS (art. 131, § 1º, I a III).
    Nota: em 2033 é 90%; de 2034 a 2077 reduz-se 1/45 de 90% (= 2%) ao ano. -/
def retencaoIbsPorCento (ano : Nat) : Nat :=
  if ano < 2029 then 0
  else if ano ≤ 2032 then 80
  else if ano = 2033 then 90
  else if ano ≤ 2077 then 90 - (ano - 2033) * 2
  else 0

theorem ibs_retencao_2032 : retencaoIbsPorCento 2032 = 80 := by decide
theorem ibs_retencao_2033 : retencaoIbsPorCento 2033 = 90 := by decide
theorem ibs_retencao_2034 : retencaoIbsPorCento 2034 = 88 := by decide
theorem ibs_retencao_2077 : retencaoIbsPorCento 2077 = 2 := by decide
theorem ibs_retencao_2078 : retencaoIbsPorCento 2078 = 0 := by decide

/-- Verifica que em todo o período de transição (2029..2077) a retenção é estritamente positiva
    e no máximo 90%, nunca ficando negativa nem ultrapassando 100%. -/
theorem ibs_retencao_limites_validos (ano : Nat) (h1 : 2029 ≤ ano) (h2 : ano ≤ 2077) :
    0 < retencaoIbsPorCento ano ∧ retencaoIbsPorCento ano ≤ 90 := by
  unfold retencaoIbsPorCento
  repeat (split <;> try omega)

end Cf88.AdctTransicao

/-
  Formalização de núcleo do Processo Legislativo da Constituição Federal de 1988 (CF/88)
  Arts. 44, 47, 60, 62 e 69.
-/

namespace Cf88

/-- Casas do Congresso Nacional (art. 44 da CF/88). -/
inductive Casa where
  | camara
  | senado
  deriving DecidableEq, Repr

/-- Número constitucional de membros de cada Casa. -/
def totalMembros : Casa → Nat
  | .camara => 513
  | .senado => 81

/-- Estado de normalidade ou exceção constitucional (art. 60, § 1º). -/
inductive EstadoConstitucional where
  | normal
  | intervencaoFederal
  | estadoDefesa
  | estadoSitio
  deriving DecidableEq, Repr

/-- Espécies normativas primárias modeladas (art. 59). -/
inductive EspecieNormativa where
  | pec
  | leiComplementar
  | leiOrdinaria
  | medidaProvisoria
  deriving DecidableEq, Repr

/-- Matérias com reserva ou vedação específica (arts. 60 § 4º e 62 § 1º). -/
inductive Materia where
  | ordinaria
  | reservadaLeiComplementar
  | aboleClausulaPetrea
  deriving DecidableEq, Repr

/-- Registro de uma votação em determinada Casa. -/
structure Votacao where
  casa : Casa
  presentes : Nat
  favoraveis : Nat
  presentes_le_total : presentes ≤ totalMembros casa
  favoraveis_le_presentes : favoraveis ≤ presentes

/-- Quórum de instalação e maioria simples (art. 47). -/
def satisfazMaioriaSimples (v : Votacao) : Prop :=
  v.presentes * 2 > totalMembros v.casa ∧ v.favoraveis * 2 > v.presentes

/-- Quórum de maioria absoluta (art. 69). -/
def satisfazMaioriaAbsoluta (v : Votacao) : Prop :=
  v.favoraveis * 2 > totalMembros v.casa

/-- Quórum de 3/5 em um turno (art. 60, § 2º). -/
def satisfazTresQuintos (v : Votacao) : Prop :=
  v.favoraveis * 5 ≥ totalMembros v.casa * 3

/-- Proposta de Emenda à Constituição validamente aprovada (art. 60, §§ 1º, 2º e 4º). -/
structure PecValida where
  estado : EstadoConstitucional
  materia : Materia
  camaraT1 : Votacao
  camaraT2 : Votacao
  senadoT1 : Votacao
  senadoT2 : Votacao
  semEstadoExcepcional : estado = .normal
  semAbolirPetrea : materia ≠ .aboleClausulaPetrea
  casasCorretas :
    camaraT1.casa = .camara ∧ camaraT2.casa = .camara ∧
    senadoT1.casa = .senado ∧ senadoT2.casa = .senado
  quorumCamara : satisfazTresQuintos camaraT1 ∧ satisfazTresQuintos camaraT2
  quorumSenado : satisfazTresQuintos senadoT1 ∧ satisfazTresQuintos senadoT2

/-- Medida Provisória materialmente admissível (art. 62, § 1º, III). -/
structure MpAdmissivel where
  materia : Materia
  naoInvadeLC : materia ≠ .reservadaLeiComplementar
  naoAbolePetrea : materia ≠ .aboleClausulaPetrea

/-! ### Teoremas de Consistência e Hierarquia de Quóruns -/

/-- Teorema 1 (Hierarquia 3/5 → Maioria Absoluta):
    Em qualquer Casa, atingir 3/5 dos membros implica atingir a maioria absoluta. -/
theorem tres_quintos_implica_maioria_absoluta (v : Votacao) :
    satisfazTresQuintos v → satisfazMaioriaAbsoluta v := by
  intro h
  unfold satisfazTresQuintos at h
  unfold satisfazMaioriaAbsoluta
  have hpos : totalMembros v.casa > 0 := by
    cases hc : v.casa <;> simp [totalMembros]
  omega

/-- Teorema 2 (Hierarquia Maioria Absoluta → Maioria Simples):
    Se uma votação atinge maioria absoluta, ela automaticamente satisfaz
    o quórum de instalação e a maioria simples dos presentes (art. 47). -/
theorem maioria_absoluta_implica_simples (v : Votacao) :
    satisfazMaioriaAbsoluta v → satisfazMaioriaSimples v := by
  intro h
  unfold satisfazMaioriaAbsoluta at h
  unfold satisfazMaioriaSimples
  have h1 := v.presentes_le_total
  have h2 := v.favoraveis_le_presentes
  omega

/-- Corolário: Todo turno de PEC aprovado satisfaz também maioria simples. -/
theorem tres_quintos_implica_simples (v : Votacao) :
    satisfazTresQuintos v → satisfazMaioriaSimples v :=
  fun h => maioria_absoluta_implica_simples v (tres_quintos_implica_maioria_absoluta v h)

/-- Teorema 3 (Limitação Circunstancial — art. 60, § 1º):
    É impossível existir uma PEC válida fora do estado de normalidade constitucional. -/
theorem pec_impossivel_em_estado_excepcional (p : PecValida)
    (h_exc : p.estado ≠ .normal) : False :=
  h_exc p.semEstadoExcepcional

/-- Teorema 4 (Vedação Material de MP — art. 62, § 1º, III):
    Medida Provisória não pode tratar de matéria reservada a lei complementar. -/
theorem mp_nao_pode_invadir_lc (m : MpAdmissivel)
    (h_lc : m.materia = .reservadaLeiComplementar) : False :=
  m.naoInvadeLC h_lc

/-! ### Verificação Exata dos Limiares Numéricos da Câmara (513) e Senado (81) -/

theorem camara_maioria_absoluta_257 : 257 * 2 > totalMembros .camara ∧ ¬(256 * 2 > totalMembros .camara) := by
  decide

theorem camara_tres_quintos_308 : 308 * 5 ≥ totalMembros .camara * 3 ∧ ¬(307 * 5 ≥ totalMembros .camara * 3) := by
  decide

theorem senado_maioria_absoluta_41 : 41 * 2 > totalMembros .senado ∧ ¬(40 * 2 > totalMembros .senado) := by
  decide

theorem senado_tres_quintos_49 : 49 * 5 ≥ totalMembros .senado * 3 ∧ ¬(48 * 5 ≥ totalMembros .senado * 3) := by
  decide

/-- Teorema Universal: Para qualquer tamanho de Casa legislativa `N ≥ 1`,
    atingir 3/5 dos votos (`5*f ≥ 3*N`) implica estritamente maioria absoluta (`2*f > N`). -/
theorem tres_quintos_implica_maioria_absoluta_geral (N f : Nat) (hN : N ≥ 1) (hf : f * 5 ≥ N * 3) :
    f * 2 > N := by
  omega

end Cf88

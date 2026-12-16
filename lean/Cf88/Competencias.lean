/-
  Formalização de Competências Federativas na CF/88 (arts. 21, 22, 23, 24, 25 e 30).
-/

namespace Cf88.Competencias

inductive Ente where
  | uniao
  | estado
  | df
  | municipio
  deriving DecidableEq, Repr

inductive TipoCompetenciaLegislativa where
  | privativaUniao       -- art. 22
  | concorrente          -- art. 24
  | residualEstado       -- art. 25, § 1º
  | interesseLocal       -- art. 30, I
  deriving DecidableEq, Repr

structure MateriaCompetencia where
  nome : String
  tipo : TipoCompetenciaLegislativa
  delegadaPorLC : Bool   -- art. 22, parágrafo único (para Estados/DF)
  deriving DecidableEq, Repr

/-- Define se um ente pode editar norma primária plena sobre a matéria. -/
def podeLegislarPleno (e : Ente) (m : MateriaCompetencia) : Bool :=
  match m.tipo, e with
  | .privativaUniao, .uniao => true
  | .privativaUniao, .estado => m.delegadaPorLC
  | .privativaUniao, .df => m.delegadaPorLC
  | .privativaUniao, .municipio => false
  | .concorrente, .uniao => false -- União limita-se a normas gerais (art. 24, § 1º)
  | .concorrente, .estado => false -- Estado tem competência suplementar (ou plena se inexistir lei federal, § 3º)
  | .concorrente, .df => false
  | .concorrente, .municipio => false
  | .residualEstado, .estado => true
  | .residualEstado, .df => true -- art. 32, § 1º
  | .residualEstado, _ => false
  | .interesseLocal, .municipio => true
  | .interesseLocal, .df => true -- art. 32, § 1º
  | .interesseLocal, _ => false

/-- Teorema 1: Sem delegação por Lei Complementar (art. 22, parágrafo único),
    nenhum Estado ou Município pode legislar plenamente sobre matéria privativa da União. -/
theorem privativa_sem_delegacao_exclui_estados_municipios
    (m : MateriaCompetencia)
    (h_priv : m.tipo = .privativaUniao)
    (h_no_del : m.delegadaPorLC = false) :
    podeLegislarPleno .estado m = false ∧ podeLegislarPleno .municipio m = false := by
  simp [podeLegislarPleno, h_priv, h_no_del]

/-- Teorema 2: Em matéria de interesse local (art. 30, I), Município e DF têm competência,
    mas a União e os Estados não têm competência plena. -/
theorem interesse_local_exclusivo_municipio_df
    (m : MateriaCompetencia)
    (h_loc : m.tipo = .interesseLocal) :
    podeLegislarPleno .municipio m = true ∧
    podeLegislarPleno .df m = true ∧
    podeLegislarPleno .uniao m = false ∧
    podeLegislarPleno .estado m = false := by
  simp [podeLegislarPleno, h_loc]

end Cf88.Competencias

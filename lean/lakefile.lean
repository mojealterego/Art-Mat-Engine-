import Lake
open Lake DSL

package artMatEngine where
  leanOptions := #[⟨`autoImplicit, false⟩]

@[default_target]
lean_lib ArtMatEngine

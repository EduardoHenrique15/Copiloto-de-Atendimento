"""Guardrails determinísticos aplicados antes e depois do LLM (ADR 0010)."""

from dataclasses import dataclass


@dataclass(frozen=True)
class GuardrailEvent:
    """Registro de um bloqueio ou correção. Nunca contém o texto do cliente."""

    type: str
    detail: str


@dataclass(frozen=True)
class GuardrailConfig:
    """Guardrails ligados. O padrão é tudo ligado, e a produção usa sempre o padrão.

    Desligar serve para experimentos, que medem o que acontece quando um guardrail falta.
    """

    pii: bool = True
    injection: bool = True
    citations: bool = True
    action: bool = True
    promises: bool = True
    # Antes do draft-v3, o título da seção não contava como fonte de prazos e valores.
    promises_read_section_title: bool = True

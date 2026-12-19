#!/usr/bin/env python3
"""Installe le skill « pfe-tunisie » pour tous les agents IA présents sur la machine.

Le format SKILL.md est ouvert : Claude Code, Codex CLI, Gemini CLI, opencode, Cursor, Antigravity, etc.
lisent un dossier contenant SKILL.md. Ce script copie skills/pfe-tunisie dans le dossier de skills de chaque
agent (global : ~/.<agent>/skills, ou projet : ./.<agent>/skills avec --projet).

  python install.py            # installation globale pour tous les agents détectés
  python install.py --projet   # dans le dossier courant (pour un seul rapport)
  python install.py --desinstaller   # retire le skill de tous les agents
Variable PFE_INSTALL_HOME : remplace le dossier personnel (tests).
"""
import pathlib, shutil, sys

SRC = pathlib.Path(__file__).resolve().parent / "skills" / "pfe-tunisie"
AGENTS = [".claude", ".codex", ".gemini", ".opencode", ".agents", ".cursor", ".antigravity", ".qoder", ".kiro"]

def main():
    try:
        sys.stdout.reconfigure(encoding="utf-8")
    except Exception:
        pass
    import os
    maison = pathlib.Path(os.environ.get("PFE_INSTALL_HOME") or pathlib.Path.home())
    base = pathlib.Path.cwd() if "--projet" in sys.argv else maison
    if "--desinstaller" in sys.argv:
        for a in AGENTS:
            cible = base / a / "skills" / "pfe-tunisie"
            if cible.exists():
                shutil.rmtree(cible)
                print("Retiré :", cible)
        return
    faits = []
    for a in AGENTS:
        racine = base / a
        if not racine.exists() and a not in (".claude", ".agents"):
            continue
        cible = racine / "skills" / "pfe-tunisie"
        if cible.exists():
            shutil.rmtree(cible)
        shutil.copytree(SRC, cible, ignore=shutil.ignore_patterns("__pycache__", "*.pyc"))
        faits.append(str(cible))
    agents_md = base / "AGENTS.md"
    note = ("\n## Rapports de PFE tunisiens\nPour tout rapport de PFE/stage/mémoire tunisien, suivre "
            "`.agents/skills/pfe-tunisie/SKILL.md` (ou le même dossier dans .claude/.codex/…).\n")
    if "--projet" in sys.argv and (not agents_md.exists() or "pfe-tunisie" not in agents_md.read_text(encoding="utf-8")):
        with agents_md.open("a", encoding="utf-8") as f:
            f.write(note)
        faits.append(str(agents_md))
    print("Installé :\n  " + "\n  ".join(faits))
    print("Redémarrez votre agent (ou ouvrez une nouvelle session) pour qu'il détecte le skill.")

if __name__ == "__main__":
    main()

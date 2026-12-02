# AI Usage Declaration

This document records how artificial intelligence (AI) tools were used during the development of the **3PTB Molecular Docking & Re-docking Validation** module, in accordance with the iGEM AI Policy.

## 1. Tools Used

| Tool | Model / Mode actually used | Purpose |
| :--- | :--- | :--- |
| Alibaba Qwen (Tongyi Qianwen) | Web chat — **Qwen quick (fast) mode** | Code comprehension, Markdown formatting, literature lookup (bulk of the text work) |
| Alibaba Qwen (Tongyi Qianwen) | Web chat — **Qwen3.7-Max** | Figure / graphic generation |
| Bohrium (玻尔) | **Kimi K3.1 Pro** and **DeepSeek-V4.1-Flash** | Benzamidine (BEN) chemical-state lookup; independent cross-verification of the citations suggested by Qwen |

> Note: most interactions with Tongyi Qianwen were carried out in the web "quick / fast" mode; the dedicated figure / graphics work was done in the web **Qwen3.7-Max** mode. Bohrium's underlying assistants used for these tasks were **Kimi K3.1 Pro** and **DeepSeek-V4.1-Flash**.

## 2. Scope of AI Assistance

AI was used **only as a productivity aid**, not as a source of scientific conclusions. Specifically:

### 2.1 Code Comprehension (Accepted)
The project included a custom RMSD calculation script (`rmsd_dry.py`). The AI (Qwen web, quick mode) was asked to explain the internal logic of this script so that the underlying algorithm could be correctly described in the documentation.

- **Prompt example**: *"Here is the full source of rmsd_dry.py. Explain what each part computes."*
- **AI output**: Identified the implementation as the **Kabsch algorithm** (SVD-based optimal rigid superposition), and explained the centering step, the determinant sign correction for reflection, and the heavy-atom filtering logic.
- **Human verification**: The algorithmic attribution was confirmed against the standard reference — **Kabsch, W. (1976). "A solution for the best rotation to relate two sets of vectors." *Acta Crystallographica Section A*, 32(5): 922–923** — and recorded in `README.md`.

### 2.2 Documentation Formatting (Accepted)
The `README.md` was initially produced with severe Markdown escaping errors (e.g. `\#`, `\&`, `\_`, unclosed code fences, broken tables). The AI (Qwen web, quick mode) was used to diagnose and repair the formatting.

- **Prompt example**: *"Check whether the content and formatting of this README have problems."*
- **AI output**: Produced an itemized defect list (escaped characters, unclosed code block, collapsed table, stray placeholder text) and a cleaned rewrite.
- **Human verification**: Every corrected value was checked against the actual project files before acceptance.

### 2.3 Literature Lookup & Verification (Accepted)
The AI (Qwen web, quick mode) was asked to retrieve the original citation for PDB entry **3PTB**. Because these references came from an AI rather than from direct author reading, they were **not accepted on the AI's word alone**: every citation proposed by Qwen was first independently cross-verified with a second AI tool, **Bohrium (玻尔) / Kimi K3.1 Pro & DeepSeek-V4.1-Flash**, and then checked against the official RCSB PDB entry before being written into `README.md`.

- **AI output (Qwen)**: Proposed *Marquart, M., Walter, J., Deisenhofer, J., Bode, W., & Huber, R., Acta Crystallographica Section B, 1983, 39(3): 480-490*.
- **Second-tool verification (Bohrium / Kimi K3.1 Pro & DeepSeek-V4.1-Flash)**: Used to corroborate the author list, journal, year and volume/page of the Qwen-suggested citations.
- **Human verification**: Final confirmation against the official RCSB PDB entry before acceptance.

### 2.4 Ligand Chemical-State Lookup (Accepted)
The protonation / tautomeric / overall chemical state of the **Benzamidine (BEN)** ligand was queried with **Bohrium (玻尔) / Kimi K3.1 Pro & DeepSeek-V4.1-Flash** during ligand preparation, to make sure the PDBQT was built with a chemically sensible state before docking.

- **Tool used**: Bohrium (玻尔) / Kimi K3.1 Pro & DeepSeek-V4.1-Flash for the chemical-state lookup; Qwen (web, quick mode) for wording the documentation.
- **Human verification**: The resulting chemical state was applied to the local `BEN_crystal.pdbqt` and re-checked by the team. The re-docking RMSD (1.048 A) that follows from this preparation was produced by local software, not by the AI.

### 2.5 Figure / Graphic Generation (Accepted)
Illustrative figures used in the project deliverables were generated with the web version of **Qwen3.7-Max** (Tongyi Qianwen). These graphics are visual aids only; any quantitative content shown in them was taken from results produced by the local docking / RMSD software, not invented by the model.

- **Tool used**: Qwen3.7-Max (web) for figure generation.
- **Human verification**: Every generated figure was reviewed by the team for correctness and consistency with the actual project data before inclusion.

## 3. What the AI Did NOT Do

The following were performed **entirely by the human team** and must not be attributed to the AI:

- **Experimental design**: Choice of receptor, ligand, search space dimensions, and exhaustiveness.
- **Software execution**: All docking runs (`vina.exe --config ...`) and RMSD calculations (`python rmsd_dry.py`) were executed locally by the team.
- **Numerical results**: The affinity values (-6.035 kcal/mol) and the RMSD (1.048 A) were produced by the local software, **not generated or estimated by the AI**.
- **Scientific interpretation**: The conclusion that the re-docking was successful under the 2 A convention was the team's own judgment.
- **Data depicted in figures**: The values rendered inside the Qwen3.7-Max-generated figures come from the local software output above; the model was used only to draw them, not to compute or fabricate them.
- **Fact-checking of AI output**: Several AI suggestions were **rejected or corrected** by the team, including:
  - An incorrect initial citation year for PDB 3PTB.
  - An incorrect receptor filename (`3PTB_rigid.pdbqt`) that did not exist in the working directory.
  - An incorrect grid size (`20x20x20`) that contradicted the actual `vina.conf`.
- **Independent verification of AI output**: The citations suggested by one AI (Qwen) and the ligand chemical-state information obtained via Bohrium (Kimi K3.1 Pro / DeepSeek-V4.1-Flash) were cross-checked between the two tools and against the primary source (RCSB PDB), rather than being accepted blindly.

## 4. Statement

No AI-generated content was submitted as original scientific work. All AI-assisted text was reviewed, verified against local project files and primary literature, and revised by the human authors, who take full responsibility for the accuracy of this repository.

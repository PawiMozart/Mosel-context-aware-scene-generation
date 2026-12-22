Mosel — Project Proposal
Working title: Context-Aware Procedural Character Scene Generation

Research area: Applied AI, image generation, computer vision and software engineering.
The central research idea
Investigate whether relatively lightweight image-generation models, particularly Stable Diffusion 1.5, can achieve more reliable and controllable character generation through specialised tools and modular workflows.

The proposed architecture is:


```mermaid
flowchart TD
    A["Natural-language input<br/>Conversational context or scene description"]
    B["Mistral Nemo<br/>Scene interpretation and structured instructions"]
    C["Pose and spatial generation<br/>Text-to-pose, OpenPose and spatial conditioning"]
    D["SD1.5 + ControlNet<br/>Conditioned image synthesis"]
    E["Generated character illustration"]

    A --> B --> C --> D --> E
```

This is a proposed architecture, not an assumption that every component already exists or will work as intended.
Proposed research questions
1. Pose accuracy: Can OpenPose and ControlNet improve the accuracy of complex character positions?
2. Natural-language interpretation: Can an LLM reliably translate conversational descriptions into structured visual instructions?
3. Spatial relationships: Can specialised conditioning improve interactions between characters, furniture and other objects?
4. Character consistency: Can modular workflows maintain a character's appearance across different scenes?
5. Computational efficiency: Can a smaller model with specialised components deliver better practical results per unit of computational resource?
Proposed methodology
We'll compare three approaches:
Approach	Description
A — General generation	Krea 2 Turbo or another suitable general-purpose baseline
B — Conventional SD1.5	SD1.5 with manually written prompts and pose references
C — Mosel	Automated scene interpretation, pose construction and specialised conditioning
All approaches will be tested against the same collection of scene descriptions wherever technically feasible.

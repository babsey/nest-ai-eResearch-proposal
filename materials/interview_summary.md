(AI-generated and human-reviewed) 

-> Write a summary of Meeting Notes: eResearch Technology Application

### Overview
Four expert meetings were conducted between June and October 2025 to gather feedback on a neuroscience simulation and modeling platform. The discussions centered on rapid prototyping, educational use, and integration of tools like NEST, NESTML, and Elephant.

### Key Themes
**Rapid Prototyping & Workflow**
All participants highlighted the value of a fast, iterative development environment. Users expect to build and test neuronal models within short timeframes, with smooth tool integration and quick turnaround cycles. Sophisticated multi-function workflows are needed, as single-function limitations were flagged as a current shortcoming.

**Educational Use**
Education emerged as a primary use case across nearly all meetings. The platform is seen as particularly valuable for biology students and early-stage researchers who lack deep technical prerequisites. Concrete use cases include bachelor practicums, master's theses, and introductory neuroscience formats (e.g., "Neuron in Action"). A web-based, cloud-hosted solution was consistently preferred to lower the barrier to entry.

### Tool Integration

**NESTML:** Identified as a critical integration, especially for iterative model development and debugging. Participants called for IDE-like functionality with good GUI support.

**Elephant:** Widely used for correlation and frequency analysis, but noted as insufficiently user-friendly in its current form. An "Elephant Desktop" integration was explicitly requested.

**PyTorch / HPC:** Interest in integrating optimization frameworks and high-performance computing targets for large-scale simulations or neuromorphic computing.

### Data Handling & Extensibility
Users need the ability to load external data, run parallel simulation components at runtime, and scan parameter spaces for model analysis. Code extensibility (estimated at 5–10% simulation code, the rest analysis) is an important design consideration.

### Industry & Clinical Applications
One meeting introduced an industry perspective, particularly around medical devices such as cochlear implants and TMS machines. The finding here was that industry is less interested in infrastructure and more in standardized, validated models. A catalog of ready-to-use, expert-validated models was proposed as a potential business opportunity, possibly linked to repositories like EBRAINS KG or ModelDB.

### Prioritized Needs

| Priority | Need |
| High | NESTML integration with fast debug cycle |
| High | Web-based / cloud deployment |
| High | Elephant integration (usability improvement) |
| Medium | Parameter space screaning |
| Medium | Data import functionality |
| Medium | Validated model catalog (industry use) | 
| Lower | Local installation |

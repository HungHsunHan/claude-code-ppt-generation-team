# AI-Powered Presentation Generation System

A sophisticated multi-agent system built with Claude Code that automatically transforms photos from technical conferences and exhibitions into professional PowerPoint presentations.

## 🎯 Overview

This system leverages Claude Code's `/agents` functionality to create a specialized workflow that processes images, extracts technical content, and generates comprehensive presentations. Perfect for summarizing technical conferences, product demonstrations, and AI-related events.

## 🏗️ System Architecture

The system uses **4 specialized agents** working in a coordinated pipeline:

### 1. **Presentation Orchestrator** (`presentation-orchestrator`)
- **Role**: Project manager and workflow coordinator
- **Responsibilities**: 
  - Manages the entire presentation creation process
  - Delegates tasks to specialized agents
  - Ensures proper handoff between pipeline stages
  - Maintains project structure and deliverables

### 2. **Image Analyzer** (`image-analyzer`)
- **Role**: Computer vision and content extraction specialist
- **Responsibilities**:
  - Performs OCR on photos containing text, diagrams, and charts
  - Reconstructs tables and flowcharts digitally
  - Generates detailed markdown analysis for each image
  - Filters out low-quality or irrelevant images

### 3. **Content Synthesizer** (`content-synthesizer`)
- **Role**: Information architect and narrative designer
- **Responsibilities**:
  - Analyzes all extracted markdown files
  - Identifies common themes and technical insights
  - Creates logical presentation structure and flow
  - Develops coherent technical narrative

### 4. **Presentation Designer** (`presentation-designer`)
- **Role**: PowerPoint creation specialist
- **Responsibilities**:
  - Transforms content outline into actual slides
  - Integrates images and reconstructed charts
  - Applies professional formatting and layouts
  - Generates final .pptx deliverable

### 5. **Quality Assurance Editor** (`quality-assurance-editor`)
- **Role**: Final review and polish specialist
- **Responsibilities**:
  - Conducts comprehensive quality review
  - Ensures professional presentation standards
  - Validates content accuracy and completeness
  - Delivers production-ready output

## 🚀 Getting Started for Claude Code Beginners

### Step 1: Set Up Your Environment

1. **Install Claude Code** following the [official documentation](https://docs.anthropic.com/en/docs/claude-code)

2. **Create your project directory**:
   ```bash
   mkdir presentation-generation-system
   cd presentation-generation-system
   ```

3. **Initialize the required folder structure**:
   ```
   📁 your-project/
   ├── 📁 00_inputs/raw_inputs/     # Put your photos here
   ├── 📁 01_processing_outputs/
   ├── 📁 02_src/
   └── 📁 03_deliverables/
   ```

### Step 2: Configure CLAUDE.md

Create a `CLAUDE.md` file in your project root with the system configuration (see the existing CLAUDE.md for complete setup).

Key sections include:
- **Agent interaction pipeline** - Defines how agents communicate
- **Folder structure blueprint** - Standardizes project organization  
- **Python environment settings** - Specifies dependencies and tools
- **Quality guidelines** - Ensures consistent technical content

### Step 3: Using the System

1. **Place your photos** in `00_inputs/raw_inputs/` folder

2. **Launch Claude Code** in your project directory:
   ```bash
   claude
   ```

3. **Invoke the orchestrator**:
   ```
   Please create a presentation from the photos in my raw_inputs folder
   ```

4. **Let the agents work**: The system will automatically:
   - Analyze all images and extract content
   - Synthesize information into a coherent narrative
   - Generate a professional PowerPoint presentation
   - Perform quality assurance review

## 🔄 The Agent Pipeline Workflow

```mermaid
graph TD
    A[User provides photo folder] --> B[presentation-orchestrator]
    B --> C[image-analyzer: Process all photos]
    C --> D[Generate .md files + reconstructed charts]
    D --> E[content-synthesizer: Create presentation outline]
    E --> F[presentation-designer: Generate PowerPoint]
    F --> G[quality-assurance-editor: Final review]
    G --> H[Deliver final .pptx to user]
```

## 💡 Key Features for Technical Conferences

- **Automatic OCR**: Extracts text from presentation slides, whiteboards, and displays
- **Chart Reconstruction**: Rebuilds tables and diagrams as editable elements
- **Technical Focus**: Optimized for AI/tech conference content
- **Deduplication**: Avoids redundant content from similar photos
- **Professional Output**: Creates executive-ready presentations

## 🛠️ Python Environment Setup

The system uses Python for specialized tasks:

**Required Environment**:
- Python 3.10+ (recommended: Anaconda environment)
- Key libraries: `python-pptx`, `matplotlib`, `pandas`, `seaborn`

**Auto-managed by agents**:
- Image processing via Claude's multimodal capabilities
- Chart generation using Python visualization libraries
- PowerPoint creation through python-pptx

## 📋 Best Practices for Beginners

### 1. Start Small
- Begin with 5-10 high-quality photos
- Test the pipeline with a simple conference session
- Gradually increase complexity as you learn the system

### 2. Photo Quality Matters
- Use clear, well-lit images of slides and displays  
- Ensure text is readable in photos
- Avoid blurry or heavily angled shots

### 3. Leverage CLAUDE.md
- The configuration file is your system's "blueprint"
- Modify it to customize agent behavior for your specific needs
- Use it to define your project's standards and requirements

### 4. Monitor Agent Communication
- Watch how agents pass information between stages
- Learn from the intermediate outputs (markdown files, outlines)
- Use this understanding to refine your input photos

## 🎨 Customization Options

- **Content Focus**: Modify CLAUDE.md to target specific technical domains
- **Output Style**: Adjust presentation templates and formatting preferences  
- **Agent Behavior**: Fine-tune individual agent instructions for your workflow
- **Quality Standards**: Define custom review criteria for final deliverables

## 🚨 Important Notes

1. **Technical Focus**: System is optimized for technical conferences and AI-related events
2. **Quality Filtering**: Low-quality or irrelevant images are automatically excluded
3. **No Personal Content**: Maintains professional, technical tone throughout
4. **Executive Audience**: Output is designed for leadership briefings and technical summaries

## 📚 Learning Resources

- [Claude Code Documentation](https://docs.anthropic.com/en/docs/claude-code)
- [Agent System Overview](https://docs.anthropic.com/en/docs/claude-code/common-workflows)
- [CLAUDE.md Configuration Guide](https://docs.anthropic.com/en/docs/claude-code/memory)

## 🤝 Contributing

This system demonstrates the power of Claude Code's agent orchestration. Feel free to:
- Adapt the agent configurations for your specific use cases
- Extend the pipeline with additional specialized agents
- Share improvements to the CLAUDE.md configuration

---

Built with ❤️ using Claude Code's multi-agent capabilities
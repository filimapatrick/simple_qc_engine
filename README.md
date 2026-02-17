# QC Engine

A Python-based MRI Quality Control Engine for analyzing and validating medical imaging datasets.

## Overview

QC Engine is a command-line tool designed to help researchers and clinicians perform quality control assessments on MRI datasets. The tool provides statistical summaries and analysis capabilities to ensure data integrity and completeness in neuroimaging studies.

## Features

- **Dataset Summary**: Generate comprehensive statistics about your dataset structure
- **File Analysis**: Count and categorize files and directories within dataset hierarchies
- **CLI Interface**: Easy-to-use command-line interface for batch processing and automation

## Installation

### From Source

1. Clone the repository:
```bash
git clone <repository-url>
cd qc_engine
```

2. Install the package:
```bash
pip install .
```

Or for development:
```bash
pip install -e .
```

### Requirements

- Python 3.9 or higher
- Click library (automatically installed with package)

## Usage

Once installed, the `qc` command will be available in your terminal.

### Dataset Summary

Generate a summary of your dataset structure:

```bash
qc summary /path/to/your/dataset
```

**Example output:**
```
Dataset Summary
----------------
Path: /Users/researcher/mri_data
Files: 1,250
Directories: 45
```

### Command Reference

```bash
qc --help                    # Show available commands
qc summary --help            # Show summary command options
qc summary <dataset_path>    # Analyze dataset at specified path
```

## Use Cases

- **Data Validation**: Verify dataset completeness before analysis
- **Quality Assurance**: Regular monitoring of data collection pipelines
- **Research Workflows**: Integration into neuroimaging preprocessing pipelines
- **Archive Management**: Assessment of stored imaging datasets

## Development

### Project Structure

```
qc_engine/
├── cli.py              # Main CLI application
├── pyproject.toml      # Package configuration
├── README.md           # This file
└── qc_engine.egg-info/ # Package metadata
```

### Contributing

1. Fork the repository
2. Create a feature branch
3. Make your changes
4. Add tests if applicable
5. Submit a pull request

## License

[Add your license information here]

## Author

Filima Patrick

## Roadmap

Future enhancements may include:
- DICOM file validation
- Image quality metrics
- Statistical reporting
- Integration with neuroimaging toolkits
- Web-based dashboard

---

For questions, issues, or feature requests, please open an issue in the project repository.
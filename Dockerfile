FROM mambaorg/micromamba:latest

# Create environment and install conda packages in one layer
RUN micromamba create -n LINGER python=3.12 bedtools pybedtools \
    -c conda-forge -c bioconda -y

SHELL ["micromamba", "run", "-n", "LINGER", "/bin/bash", "-c"]

# Install LingerGRN and remaining dependencies from GitHub
RUN pip install git+https://github.com/mkbwang/LingerGRN.git

ENV ENV_NAME=LINGER
RUN echo "micromamba activate LINGER" >> ~/.bashrc

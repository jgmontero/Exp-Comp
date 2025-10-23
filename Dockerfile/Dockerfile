# Using 'bookworm-slim' for a smaller, more consistent base image,
# which helps avoid dependency/binary execution issues.
FROM debian:bookworm-slim

# Set the working directory for subsequent instructions
WORKDIR /app

# Set environment variable to ensure silent, non-interactive installation
ENV DEBIAN_FRONTEND=noninteractive

# Install all necessary tools, including the new Python dependencies, in one layer.
RUN apt-get update && \
    apt-get install -y --no-install-recommends \
        build-essential \
        g++ \
        make \
        python3 \
        python3-pip \
        nano \
        openjdk-17-jdk \
        golang \
        locales && \
    \
    # Install Python libraries including Snakemake and statistical packages
    # Use --break-system-packages to bypass Debian's PEP 668 restriction.
    python3 -m pip install --no-cache-dir --break-system-packages \
        numpy \
        snakemake \
        pandas \
        statsmodels \
        seaborn \
        matplotlib && \
    \
    # Clean up APT cache to reduce image size and configure locale for nano
    rm -rf /var/lib/apt/lists/* && \
    # Generate and set a default locale (necessary for tools like nano and matplotlib)
    locale-gen en_US.UTF-8

# --- NEW: Copy Snakemake Pipeline Files ---
# Copy your application files into the container's working directory (/app)
COPY . /app

# Verification step (good for debugging the build)
RUN g++ --version && \
    make --version && \ 
    python3 --version && \
    pip3 --version && \
    java --version && \
    javac --version && \
    go version && \
    python3 -c "import numpy, snakemake, pandas, statsmodels, seaborn, matplotlib; print('Analysis packages installed')"

# Use CMD to specify the default command when the container starts.
# You will override this command to run Snakemake.
CMD ["bash", "run_all.sh"]

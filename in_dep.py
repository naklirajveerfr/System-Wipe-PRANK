import subprocess
import sys

def install_package(package_name):
    """Installs a Python package using pip."""
    try:
        subprocess.check_call([sys.executable, "-m", "pip", "install", package_name])
        print(f"Successfully installed {package_name}.")
    except subprocess.CalledProcessError:
        print(f"Failed to install {package_name}.")

if __name__ == "__main__":
    packages = ["pycaw", "psutil"]
    for package in packages:
        install_package(package)

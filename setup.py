from pathlib import Path

from setuptools import find_packages, setup


def _read_requirements(filename: str) -> list[str]:
    path = Path(__file__).parent / filename
    if not path.exists():
        return []
    return [
        line.strip()
        for line in path.read_text().splitlines()
        if line.strip() and not line.lstrip().startswith("#")
    ]


setup(
    name="libero",
    packages=[p for p in find_packages() if p.startswith("libero")],
    install_requires=_read_requirements("requirements.txt"),
    extras_require={
        "extras": _read_requirements("extra_requirements.txt"),
    },
    eager_resources=["*"],
    include_package_data=True,
    python_requires=">=3.10",
    description="LIBERO-plus: In-Depth Robustness Analysis For Vision-Language-Action Models",
    author="Anonymous",
    author_email="Anonymous",
    version="0.1.0",
    long_description="LIBERO-plus",
    long_description_content_type="text/markdown",
    entry_points={
        "console_scripts": [
            "lifelong.main=libero.lifelong.main:main",
            "lifelong.eval=libero.lifelong.evaluate:main",
            "libero.config_copy=scripts.config_copy:main",
            "libero.create_template=scripts.create_template:main",
        ]
    },
)

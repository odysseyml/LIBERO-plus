import os
import yaml

# This is a default path for localizing all the benchmark related files
libero_config_path = os.environ.get(
    "LIBERO_CONFIG_PATH", os.path.expanduser("~/.libero")
)
config_file = os.path.join(libero_config_path, "config.yaml")


def get_default_path_dict(custom_location=None):
    if custom_location is None:
        benchmark_root_path = os.path.dirname(os.path.abspath(__file__))
    else:
        benchmark_root_path = custom_location

    bddl_files_default_path = os.path.join(benchmark_root_path, "./bddl_files")
    init_states_default_path = os.path.join(benchmark_root_path, "./init_files")
    dataset_default_path = os.path.join(benchmark_root_path, "../datasets")
    assets_default_path = os.path.join(benchmark_root_path, "./assets")

    return {
        "benchmark_root": benchmark_root_path,
        "bddl_files": bddl_files_default_path,
        "init_states": init_states_default_path,
        "datasets": dataset_default_path,
        "assets": assets_default_path,
    }


def _ensure_config_file():
    """Create the config file with defaults if it does not exist.

    Older versions of this module prompted via ``input()`` at import time,
    which is incompatible with use as a subpackage of a larger project. We
    now silently fall back to the default paths; users can override paths
    by editing the config file or setting ``LIBERO_CONFIG_PATH``.
    """
    if not os.path.exists(libero_config_path):
        os.makedirs(libero_config_path, exist_ok=True)
    if not os.path.exists(config_file):
        with open(config_file, "w") as f:
            yaml.dump(get_default_path_dict(), f)


def get_libero_path(query_key):
    _ensure_config_file()
    with open(config_file, "r") as f:
        config = dict(yaml.load(f.read(), Loader=yaml.FullLoader))

    assert (
        query_key in config
    ), f"Key {query_key} not found in config file {config_file}. You need to modify it. Available keys are: {config.keys()}"
    return config[query_key]


def set_libero_default_path(custom_location=os.path.dirname(os.path.abspath(__file__))):
    print(
        "[Warning] You are changing the default path for Libero config. This will affect all the paths in the config file."
    )
    new_config = get_default_path_dict(custom_location)
    if not os.path.exists(libero_config_path):
        os.makedirs(libero_config_path, exist_ok=True)
    with open(config_file, "w") as f:
        yaml.dump(new_config, f)


_ensure_config_file()

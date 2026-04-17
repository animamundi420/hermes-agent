from tools.environments.local import LocalEnvironment


def test_local_environment_preserves_constructor_cwd(tmp_path):
    env = LocalEnvironment(cwd=str(tmp_path), timeout=10)
    try:
        assert env.cwd == str(tmp_path)
    finally:
        env.cleanup()


def test_local_environment_execute_uses_constructor_cwd_by_default(tmp_path):
    env = LocalEnvironment(cwd=str(tmp_path), timeout=10)
    try:
        pwd_result = env.execute("pwd")
        assert pwd_result["returncode"] == 0
        assert pwd_result["output"].strip() == str(tmp_path)

        python_result = env.execute("python3 -c 'import os; print(os.getcwd())'")
        assert python_result["returncode"] == 0
        assert python_result["output"].strip() == str(tmp_path)
    finally:
        env.cleanup()

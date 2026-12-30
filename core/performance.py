import subprocess


def set_cpu_quota(percent: int) -> None:
    if percent <= 0:
        raise ValueError("CPU quota must be positive.")

    result = subprocess.run(
        [
            "systemctl",
            "--user",
            "list-units",
            "--type=scope",
            "--state=running",
            "--no-legend",
            "--plain",
            "app-steam-app1041320-*.scope",
        ],
        capture_output=True,
        text=True,
        check=True,
        timeout=5,
    )

    scopes = [line.split()[0] for line in result.stdout.splitlines() if line.strip()]

    if len(scopes) != 1:
        raise RuntimeError(f"Expected one game scope, found {len(scopes)}.")

    subprocess.run(
        [
            "systemctl",
            "--user",
            "set-property",
            "--runtime",
            scopes[0],
            f"CPUQuota={percent}%",
        ],
        check=True,
        timeout=5,
    )

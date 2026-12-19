import os
import platform
import subprocess
from pathlib import Path

repo_dir = Path(__file__).resolve().parent
desktop_dir = Path.home() / "Desktop"
system = platform.system()

if system == "Windows":
    bat_path = repo_dir / "launch.bat"
    shortcut_path = desktop_dir / "Stock Strategy Lab.lnk"
    ps_cmd = (
        f'$ws = New-Object -ComObject WScript.Shell; '
        f'$s = $ws.CreateShortcut("{shortcut_path}"); '
        f'$s.TargetPath = "{bat_path}"; '
        f'$s.WorkingDirectory = "{repo_dir}"; '
        f'$s.Save()'
    )
    subprocess.run(["powershell", "-Command", ps_cmd], check=True)
    print(f"Created Windows desktop shortcut: {shortcut_path}")

elif system == "Darwin":
    cmd_path = repo_dir / "launch.command"
    alias_path = desktop_dir / "Stock Strategy Lab.command"
    if alias_path.exists() or alias_path.is_symlink():
        alias_path.unlink()
    alias_path.symlink_to(cmd_path)
    print(f"Created macOS desktop launcher: {alias_path}")

else:
    sh_path = repo_dir / "launch.sh"
    desktop_file = desktop_dir / "Stock-Strategy-Lab.desktop"
    content = f"""[Desktop Entry]
Version=1.0
Type=Application
Name=Stock Strategy Lab
Comment=Launch Local Stock Strategy Simulator & Mock Trade Desk
Exec={sh_path}
Icon=utilities-system-monitor
Terminal=false
Categories=Office;Finance;Development;
"""
    desktop_file.write_text(content)
    os.chmod(desktop_file, 0o755)
    print(f"Created Linux desktop icon: {desktop_file}")

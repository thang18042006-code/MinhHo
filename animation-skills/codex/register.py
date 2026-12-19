"""Create the Codex entries for the installed, MIT-licensed animation kit."""
from pathlib import Path
import json, os, shlex, shutil
root = Path(__file__).resolve().parent
kit = (root / "kit").resolve()
dest = Path(os.environ.get("CODEX_HOME", Path.home()/".codex")) / "skills"
catalog = {
    "anthropic": ("Locked Horizon", "Dựng phim ngắn chuyển cảnh theo đường chân trời"),
    "breakdown": ("3D Breakdown", "Tách lớp sản phẩm 3D và gắn nhãn từng linh kiện"),
    "dan-koe": ("Dan Koe", "Vẽ cây phân nhánh và hoạt hình nét mảnh đen trắng"),
    "graph": ("Animated Graph", "Vẽ biểu đồ đường và đếm số theo dữ liệu"),
    "kurzgesagt": ("Kurzgesagt", "Minh họa khoa học và vũ trụ bằng đồ họa vector"),
    "low-poly": ("Low Poly", "Dựng phim 3D đa giác thấp với phong cách hoài cổ"),
    "map-route": ("Map Route", "Vẽ lộ trình trên bản đồ thành phố 3D"),
    "minecraft": ("Voxel Builder", "Dựng cảnh hoạt hình xây nhà bằng các khối voxel"),
    "minimalistic-graphics": ("Minimal Motion", "Tạo hoạt hình tối giản với bậc thang và chấm sáng"),
    "ps2": ("PS2 Era", "Dựng cảnh 3D theo phong cách trò chơi đầu thập niên 2000"),
    "roblox": ("Block Characters", "Kể chuyện hoạt hình 3D với nhân vật hình khối"),
    "sims": ("Life Simulator", "Dựng hoạt hình mô phỏng cuộc sống nhìn từ trên cao"),
    "stick-figure": ("Stick Figure", "Làm video người que với lời kể, phụ đề và âm thanh"),
    "vox": ("Vox", "Giải thích bằng hoạt hình cắt dán giấy và bản đồ"),
    "zach-3d-films": ("Zach 3D Films", "Làm video giải thích 3D với lời kể và phụ đề"),
}
def quote(x):
    return json.dumps(x, ensure_ascii=False)
dest.mkdir(parents=True, exist_ok=True)
for name in catalog:
    path = dest / name
    if (path.exists() or path.is_symlink()) and path.resolve() != root / "skills" / name:
        if not ((path/'SKILL.md').is_file() and f'SKILL_DIR={shlex.quote(str(root / "skills" / name))}\n' in (path/'SKILL.md').read_text()):
            raise SystemExit(f"Existing skill left untouched at {path}")
for name, (title, vi) in catalog.items():
    folder = root / "skills" / name
    src = "zach-d-films" if name == "zach-3d-films" else name
    raw = (root.parent / "skills" / src / "SKILL.md").read_text()
    meta, body = raw.split("---\n", 2)[1:]
    desc = meta.split("description: ", 1)[1].strip()
    desc = desc.replace("/" + src, "$" + name)
    body = body.replace("/" + src, "$" + name)
    if src != name:
        desc += " Also known as /zach-d-films."
    metadata = f"---\nname: {name}\ndescription: {quote(vi + '. ' + desc)}\n---\n"
    assert len(desc)+len(vi) < 1000
    preamble = """## Codex
Use the requested language for captions and labels. Keep accents and check that fonts display them correctly. Work in a new project folder, preserving installed templates and existing user files. Set these variables in each shell used to run this skill.
"""
    if name in ("zach-3d-films", "stick-figure"):
        preamble += """The included Kokoro and Parakeet scripts use English. For another language, use a matching voice and timing source or a supplied recording. Check caption alignment.\n"""
    body = body.replace('## First use\nThis skill\'s folder is the "Base directory" Claude Code shows when it loads it.\n',preamble)
    body = body.replace('SKILL_DIR="<base directory of this skill>"', "SKILL_DIR=" + shlex.quote(str(folder)))
    body = body.replace('~/reels/pirate','./pirate')
    body = '\n'.join('KIT=' + shlex.quote(str(kit)) + '\nexport PLAYWRIGHT_BROWSERS_PATH="$KIT/browsers"\nexport GL=swiftshader DO_NOT_TRACK=1 ONNXRUNTIME_NODE_INSTALL_CUDA=skip' if line.startswith('KIT=$(') else line for line in body.split('\n'))
    if '### On Windows' in body:
        body = body.split('### On Windows')[0] + '## The engine' + body.split('## The engine',1)[1]
    assert "Claude Code" not in body and "<base directory" not in body and folder.is_dir()
    (folder/"SKILL.md").write_text(metadata + body)
    (folder/"agents").mkdir(exist_ok=True)
    prompt=f"Dùng ${name} để tạo một video dọc theo mô tả của tôi."
    (folder/"agents"/"openai.yaml").write_text(f"interface:\n  display_name: {quote(title)}\n  short_description: {quote(vi)}\n  default_prompt: {quote(prompt)}\n")
    path = dest / name
    if path.is_symlink() and path.resolve() == folder:
        path.unlink()
    path.mkdir(exist_ok=True)
    (path/"agents").mkdir(exist_ok=True)
    for file in ["SKILL.md", "agents/openai.yaml"]:
        shutil.copy2(folder/file, path/file)
    for file in folder.iterdir():
        if file.name not in ("agents", "SKILL.md", "__pycache__"):
            link = path / file.name
            if not link.exists() and not link.is_symlink():
                link.symlink_to(file, target_is_directory=file.is_dir())
    print(name, "->", path)

"""Export only one task's Agent-visible files. Does not run any Harness."""
from pathlib import Path
import argparse,json,shutil

ROOT=Path(__file__).resolve().parent

def main():
    parser=argparse.ArgumentParser(description='只导出单题Agent输入；evaluator不导出')
    parser.add_argument('task_id')
    parser.add_argument('--out',type=Path,required=True)
    args=parser.parse_args()
    catalog=[json.loads(line) for line in (ROOT/'catalog.jsonl').read_text(encoding='utf-8').splitlines() if line]
    selected=next((x for x in catalog if x['id']==args.task_id),None)
    if selected is None:parser.error('未知任务ID')
    source=(ROOT/selected['agent_dir']).resolve()
    target=args.out.resolve()
    data_root=Path(json.loads((ROOT/'build_info.json').read_text(encoding='utf-8'))['source_root']).resolve()
    if target.exists():parser.error('输出目录必须尚不存在，避免覆盖已有文件')
    if target.is_relative_to(ROOT.parent) or target.is_relative_to(data_root):
        parser.error('运行目录必须位于任务仓库和原资料目录之外')
    if any(p.is_symlink() for p in source.rglob('*')):parser.error('输入包含符号链接，拒绝导出')
    shutil.copytree(source,target)
    print(str(target))
    print('仅此目录可挂载给被测Harness；文件系统隔离需由运行器实施。')

if __name__=='__main__':main()

"""Create/check public board bundle manifests. Never reads flash/NVS/model backups."""
import argparse, hashlib, json, re
from pathlib import Path

FILES=('flash_args','bootloader.bin','partition-table.bin','robotos_board.bin','flasher_args.json','firmware-capabilities.json')
BOARDS=('es3c28p','ws28p')

def manifest(root,board):
    folder=root/'fw'/board
    image=(folder/'robotos_board.bin').read_bytes()
    versions=set(re.findall(rb'robotos-fw/(\d+\.\d+\.\d+(?:-[A-Za-z0-9.]+)?)',image))
    if len(versions)!=1: raise ValueError(f'{board}: expected one firmware identity')
    version=versions.pop().decode()
    sha=lambda name:hashlib.sha256((folder/name).read_bytes()).hexdigest()
    capabilities=json.loads((folder/'firmware-capabilities.json').read_text())
    if capabilities['board']!=board or capabilities['appSha256']!=sha('robotos_board.bin') or capabilities['partitionSha256']!=sha('partition-table.bin'):
        raise ValueError(f'{board}: capability metadata does not match bundle')
    layout=json.loads((folder/'flasher_args.json').read_text())
    if set(layout['flash_files'].values())!={'bootloader.bin','partition-table.bin','robotos_board.bin'}:
        raise ValueError(f'{board}: unexpected flash files')
    args=(folder/'flash_args').read_text().splitlines()
    if dict(line.split() for line in args[1:] if line.strip())!=layout['flash_files']:
        raise ValueError(f'{board}: flash_args does not match JSON layout')
    result={'schemaVersion':1,'board':board,'version':version,'protocol':3,'releaseRef':f'v{version}',
            'files':{name:{'size':(folder/name).stat().st_size,'sha256':sha(name)} for name in FILES}}
    report_path=folder/'memory-report.json'
    if report_path.exists():
        report=json.loads(report_path.read_text())
        if report.get('schemaVersion')!=1 or report.get('board')!=board or report.get('version')!=version or report.get('appSha256')!=sha('robotos_board.bin'):
            raise ValueError(f'{board}: build memory report does not match application')
        result['buildMemory']={'file':'memory-report.json','size':report_path.stat().st_size,'sha256':sha('memory-report.json'),
                               'imageBytes':report['imageBytes'],'regions':report['regions']}
    return result

def main():
    parser=argparse.ArgumentParser();parser.add_argument('--write',action='store_true');args=parser.parse_args()
    root=Path(__file__).resolve().parents[1]
    versions=set()
    for board in BOARDS:
        if args.write:
            for name in FILES:
                if name.endswith('.json') or name=='flash_args':
                    path=root/'fw'/board/name
                    path.write_bytes(path.read_bytes().replace(b'\r\n',b'\n'))
        expected=manifest(root,board);versions.add(expected['version']);path=root/'fw'/board/'manifest.json'
        if args.write:path.write_bytes((json.dumps(expected,indent=2)+'\n').encode('utf-8'))
        elif json.loads(path.read_text())!=expected:raise ValueError(f'{board}: manifest is stale')
        print(f'{board}: {expected["version"]}, all six files verified')
    if len(versions)!=1:raise ValueError('Both board bundles must have the same release version')

if __name__=='__main__':main()

import os
import shutil
import subprocess

deleted = []

def rm_path(p):
    if not os.path.exists(p):
        return
    if os.path.isdir(p):
        subprocess.run(f'git rm -r -f "{p}"', shell=True, stderr=subprocess.DEVNULL)
        if os.path.exists(p):
            shutil.rmtree(p, ignore_errors=True)
    else:
        subprocess.run(f'git rm -f "{p}"', shell=True, stderr=subprocess.DEVNULL)
        if os.path.exists(p):
            os.remove(p)
    deleted.append(p)

# sourcewright-prototype legacy files & qa/
for f in ['build_prototype.py', 'check_prototype.py', 'generate_all.py', 'generate_part2.py', 'test_server.py']:
    rm_path(f'sourcewright-prototype/{f}')
rm_path('sourcewright-prototype/qa')

# root build_doc_page.js
rm_path('build_doc_page.js')

# extract/ (everything else now that copy-source.txt moved)
rm_path('extract')

# qa/verification/screens, evidence, json, package.json, package-lock.json, node_modules
rm_path('qa/verification/screens')
rm_path('qa/verification/evidence')
rm_path('qa/verification/package.json')
rm_path('qa/verification/package-lock.json')
if os.path.exists('qa/verification/node_modules'):
    shutil.rmtree('qa/verification/node_modules', ignore_errors=True)
if os.path.exists('qa/verification'):
    for f in list(os.listdir('qa/verification')):
        if f.endswith('.json'):
            rm_path(f'qa/verification/{f}')

# root temporary build/fix/audit helper scripts from earlier sessions (not needed once tools/ exists)
legacy_root = [
    'append_v2_changes.js', 'apply_copy_source_fixes.js', 'capture_qa_screenshots.js',
    'check_base.py', 'check_breadcrumbs.js', 'check_tokens.py', 'collect_dom_evidence.js',
    'compare_step0.js', 'diff_inspector.py', 'extract_nodes_spatial.py', 'find_double_numbers.py',
    'find_extras.py', 'fix_accordions.js', 'fix_canonical_pages.py', 'fix_copy_source_v3.js',
    'generate_copy_diff.py', 'generate_frames_12_13_14.py', 'generate_h1_comparison.js',
    'inspect_all_frames.py', 'inspect_article_layout.js', 'inspect_layouts.py',
    'inspect_missing.py', 'inspect_screenshots.py', 'inspect_twocol.js', 'rebuild_stage_page.py',
    'run_h2_audit.js', 'run_h3_suite.js', 'run_h4_suite.js', 'run_h5_suite.js',
    'run_h6_suite.js', 'run_h7_suite.js', 'search_forbidden.py', 'search_refs.js',
    'spatial_audit.py', 'summarize_diff.py', 'test_capture_about.js', 'test_diff.py',
    'update_copy_source.js', 'update_copy_source_v3.js', 'update_frames_12_to_17.py',
    'update_frames_4_to_7.py', 'update_frames_8_to_11.py', 'update_home.py',
    'update_insights.js', 'update_services_blueprint.py', 'run_step2_mv.py'
]
for f in legacy_root:
    rm_path(f)

# __pycache__
for dirpath, dirnames, _ in os.walk('.'):
    if '__pycache__' in dirnames:
        shutil.rmtree(os.path.join(dirpath, '__pycache__'), ignore_errors=True)
        deleted.append(os.path.join(dirpath, '__pycache__'))

print(f'Deleted {len(deleted)} legacy items.')

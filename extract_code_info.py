import marshal
import dis

def extract_code_info(pyc_path):
    with open(pyc_path, 'rb') as f:
        # Skip magic number and timestamp
        f.read(16)
        code = marshal.load(f)
    
    print(f"=== {pyc_path} ===")
    print(f"Docstring: {code.co_consts[0] if code.co_consts and isinstance(code.co_consts[0], str) else 'None'}")
    print(f"\nTop-level names: {code.co_names}")
    
    # Find nested code objects
    for i, const in enumerate(code.co_consts):
        if isinstance(const, type(code)):
            print(f"\n--- Code object {i} ---")
            print(f"Name: {const.co_name}")
            print(f"Varnames: {const.co_varnames}")
            print(f"Names: {const.co_names[:15]}")  # First 15 names
            if const.co_consts:
                print(f"First few constants: {const.co_consts[:10]}")

extract_code_info('__pycache__/heuristic_schedulers.cpython-311.pyc')
print("\n" + "="*50 + "\n")
extract_code_info('__pycache__/job_scheduling_env.cpython-311.pyc')


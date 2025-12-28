import marshal

def extract_methods(code_obj, depth=0, max_depth=3):
    """Recursively extract method information from code objects"""
    info = {}
    if depth > max_depth:
        return info
    
    info['name'] = code_obj.co_name
    info['varnames'] = code_obj.co_varnames
    info['argcount'] = code_obj.co_argcount
    info['names'] = code_obj.co_names[:20]
    
    # Extract nested code objects (methods)
    methods = []
    for const in code_obj.co_consts:
        if isinstance(const, type(code_obj)):
            methods.append(extract_methods(const, depth + 1, max_depth))
    if methods:
        info['methods'] = methods
    
    return info

# Extract from heuristic_schedulers
with open('__pycache__/heuristic_schedulers.cpython-311.pyc', 'rb') as f:
    f.read(16)
    code = marshal.load(f)

print("=== HEURISTIC_SCHEDULERS ===")
for i, const in enumerate(code.co_consts):
    if isinstance(const, type(code)) and const.co_name in ['HeuristicScheduler', 'FIFOScheduler', 'ShortestJobFirstScheduler', 'LongestJobFirstScheduler', 'RoundRobinScheduler', 'RandomScheduler']:
        print(f"\n--- {const.co_name} ---")
        info = extract_methods(const)
        print(f"Varnames: {info['varnames']}")
        print(f"Names: {info['names']}")
        if 'methods' in info:
            for m in info['methods']:
                print(f"  Method: {m['name']}, Args: {m['varnames'][:m['argcount']]}")

# Extract from job_scheduling_env
with open('__pycache__/job_scheduling_env.cpython-311.pyc', 'rb') as f:
    f.read(16)
    code = marshal.load(f)

print("\n=== JOB_SCHEDULING_ENV ===")
for i, const in enumerate(code.co_consts):
    if isinstance(const, type(code)) and const.co_name == 'JobSchedulingEnv':
        print(f"\n--- {const.co_name} ---")
        info = extract_methods(const)
        print(f"Varnames: {info['varnames']}")
        print(f"Names: {info['names']}")
        if 'methods' in info:
            for m in info['methods']:
                print(f"  Method: {m['name']}, Args: {m['varnames'][:m['argcount']]}")


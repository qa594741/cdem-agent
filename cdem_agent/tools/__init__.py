"""工具包。导入顺序 = 工具在注册表里的顺序 = 给模型看的顺序。新增工具模块在这里加一行导入。"""
from . import query      # noqa: F401  search_api get_api get_global_var get_fields get_monitor_names search_cases get_case
from . import workfile   # noqa: F401  list_files read_file submit_plan write_file run_script finish
from . import docs       # noqa: F401  list_docs read_doc（技能对比实验用，按配置档开放）
from . import browse     # noqa: F401  browse_api workflow_step browse_docs open_doc（按配置档 extra_tools 开放）
from . import interact   # noqa: F401  ask_user（有用户在线时开放）
from . import result_tools  # noqa: F401  list_results read_monitor read_field plot_result check_results report_template（extra_tools 里有 results 时开放）
from .registry import REGISTRY, get, specs  # noqa: F401

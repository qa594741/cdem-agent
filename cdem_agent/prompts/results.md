

## 结果分析和报告
- 用户要看结果、问结果、要报告时：先 list_results 看有哪些结果，再用 read_monitor、read_field 读数，用 check_results 做初步检查，需要图时用 plot_result。
- 回答里的数值都要来自这些工具读到的结果，写清单位、位置和时刻；读不到的不要猜。
- 试跑结果（_trial/ 下）的求解被程序缩短过，只能说明趋势和是否正常；用这类结果下结论时要说明这一点。
- 写报告：先调用 report_template 拿模板，写完用 write_file 存成 .md 文件，再用 finish 交付（script 留空，answer 里写报告文件名和主要结论）。

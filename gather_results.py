from datetime import datetime

from Graph.graph_reader import create_graph
from Problems.few import few
from Problems.many import find_many
from Problems.none import none
from Problems.alternate import alternate
from Problems.some import some

import os
import sys
sys.setrecursionlimit(100000)


def measure_none(graph) -> tuple[int, str]:
    start = datetime.now()
    res = none(graph)
    end = datetime.now()
    
    return  res, (str(round((end - start).total_seconds() * 1000, 3)) + " ms")

def measure_few(graph, none_res) -> tuple[int, str]:
    start = datetime.now()
    res = few(graph, none_res)
    end = datetime.now()
    return res, (str(round((end - start).total_seconds() * 1000, 3)) + " ms")

def measure_alternate(graph) -> tuple[bool, str]:
    start = datetime.now()
    res = alternate(graph)
    end = datetime.now()

    return  res, (str(round((end - start).total_seconds() * 1000, 3)) + " ms")

def measure_many(graph) -> tuple[int, str]:
    start = datetime.now()
    res = find_many(graph)
    end = datetime.now()

    return  res, (str(round((end - start).total_seconds() * 1000, 3)) + " ms")


def measure_some(graph, many_result: int|None = None) -> tuple[bool, str]:
    start = datetime.now()
    res = some(graph, many_result > 0 if many_result != None else many_result)
    end = datetime.now()

    return  res, (str(round((end - start).total_seconds() * 1000, 3)) + " ms")


def measure_all(graph, filename):
    graph_size = graph.V()
    filename

    # call None
    result_none, time_none = measure_none(graph)
    
    # call Few
    result_few, time_few = measure_few(graph, result_none)

    # call Alternate
    result_alternate, time_alternate = measure_alternate(graph)
   
    # call Many
    result_many, time_many = measure_many(graph)

    # call Some
    result_some, time_some = measure_some(graph, result_many)
   
    return [filename, graph_size, result_alternate, result_few, result_many, result_none, result_some, time_alternate, time_few, time_many, time_none, time_some]

def create_output_folder():
    if not os.path.exists('graph-output'):
        os.makedirs('graph-output')

def write_txt_results(results):
    with open('graph-output/results.txt', 'w') as f:
        results = [["instance", "n", "A", "F", "M", "N",
                    "S", "At", "Ft", "Mt", "Nt", "St"]] + results

        for res in results:
            f.write("{}\n".format("\t".join([str(x if x != None else '?') for x in res])))


def write_tex_results(results, filename='results'):
    start = """
\\medskip
\\begin{longtable}{lrrrrrr}
\\toprule
\tInstance name & $n$ & A & F & M & N & S\\\\
\t\\midrule
"""
    end = """
\t\\bottomrule
\\end{longtable}
\\medskip
"""

    with open(f'graph-output/{filename}.tex', 'w') as f:
        f.write(start)
        for res in results:
            if res[1] >= 500:
                f.write("\t{}\\\\\n".format(" & ".join([str(x if x != None else '?') for x in res[:7]]))) 
        f.write(end)


def save_results(results):
    create_output_folder()
    print(results)
    results = sorted(results, key=lambda x: x[0]) #sort by file name

    write_txt_results(results)
    write_tex_results(results)

    # smallResults = [res for res in results if int(res[1]) >= 500] #If the amount of vertices in the graph is small
    # write_tex_results(smallResults, filename='results-large')

if __name__ == "__main__":
    counter = 0
    files = os.listdir("./data")
    results = []
    for file in files:
        if counter > 10: break
        if file == 'README.md': continue 
        try:
            print(file)
            graph = create_graph(file)
            results.append(measure_all(graph, file))
        except Exception as e:
            print(e)
            print(file)
    save_results(results)
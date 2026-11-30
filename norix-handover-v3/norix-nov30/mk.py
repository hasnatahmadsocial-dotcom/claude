import json,sys
exec(open('nf30.py').read().split("if __name__")[0])
i=int(sys.argv[1]); tab=sys.argv[2]
R=build(tab,content(P[i]))[0] if isinstance(build(tab,content(P[i])),tuple) else build(tab,content(P[i]))
json.dump(R,open(f'req_n{i+1}.json','w'),ensure_ascii=False)
print(len(json.dumps(R,ensure_ascii=False)),len(R))

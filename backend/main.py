from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
import uvicorn

app = FastAPI(title="银鳕鱼亲本智能选育系统")

# 跨域（保证前端能访问）
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# 登录请求模型
class LoginRequest(BaseModel):
    username: str
    password: str

# ------------------------------
# 登录接口（完全不动！你原来的代码）
# ------------------------------
@app.post("/api/login")
def login(req: LoginRequest):
    if req.username == "admin" and req.password == "123456":
        return {
            "code": 200,
            "msg": "登录成功",
            "token": "ok"
        }
    return {"code": 401, "msg": "账号或密码错误"}

# ------------------------------
# 下面全部是【新增接口】
# 不会影响登录！不会影响页面！
# ------------------------------

@app.get("/api/dashboard")
def dashboard():
    return {"code":200,"data":{"total_parent":120,"male_count":62,"female_count":58,"batch_count":26}}

@app.get("/api/parents")
def get_parents():
    return {"code":200,"data":[]}

@app.post("/api/parent/add")
def add_parent():
    return {"code":200,"msg":"添加成功"}

@app.get("/api/phenotype/{code}")
def get_phenotype(code: str):
    return {"code":200,"data":{"name":"银鳕"+code,"gender":"雄性","score":95,"status":"健康","length":620,"height":145,"weight":3200,"gonad":"Ⅲ期"}}

@app.get("/api/pedigree/{pid}")
def get_pedigree(pid: int):
    return {"code":200,"data":{"self":{},"father":{},"mother":{},"children":[]}}

@app.get("/api/breed/suggest")
def breed_suggest():
    return {"code":200,"data":{"males":[],"females":[]}}

@app.get("/api/batch/list")
def batches():
    return {"code":200,"data":[]}

@app.get("/api/log/list")
def logs():
    return {"code":200,"data":[]}

# ------------------------------
# 启动（不动）
# ------------------------------
if __name__ == "__main__":
    uvicorn.run("main:app", host="127.0.0.1", port=8000, reload=True)
import { NextRequest, NextResponse } from "next/server"
import { spawn } from "child_process"
import path from "path"

export async function POST(req: NextRequest) {
  try {
    const projectRoot = process.cwd()
    const pythonScriptPath = path.join(
      projectRoot,
      "爬虫进阶",
      "第一章js逆向",
      "012lessons",
      "textdemo.py"
    )

    const fs = require('fs')
    if (!fs.existsSync(pythonScriptPath)) {
      return NextResponse.json(
        {
          status: "error",
          __NS_sig3: null,
          message: `Python 脚本不存在: ${pythonScriptPath}`,
        },
        { status: 404 }
      )
    }

    try {
      const params = {
        url: "https://cp.kuaishou.com/rest/v2/creator/pc/authority/account/current"
      }
      const paramsJson = JSON.stringify(params)

      const result = await new Promise<{ stdout: string; stderr: string }>((resolve, reject) => {
        const pythonProcess = spawn("python", [pythonScriptPath, paramsJson], {
          cwd: projectRoot,
        })

        let stdout = ""
        let stderr = ""

        pythonProcess.stdout.on("data", (data) => {
          stdout += data.toString()
        })

        pythonProcess.stderr.on("data", (data) => {
          stderr += data.toString()
        })

        pythonProcess.on("close", (code) => {
          if (code === 0) {
            resolve({ stdout, stderr })
          } else {
            reject(new Error(`Python 进程退出，代码: ${code}, 错误: ${stderr}`))
          }
        })

        pythonProcess.on("error", (error) => {
          reject(error)
        })
      })

      if (result.stderr && result.stderr.trim().length > 0) {
        console.error("Python 脚本错误:", result.stderr)
        return NextResponse.json(
          {
            status: "error",
            __NS_sig3: null,
            message: "sigi3 计算失败",
          },
          { status: 500 }
        )
      }

      const output = result.stdout.trim()
      
      try {
        const parsedOutput = JSON.parse(output)
        
        if (parsedOutput.status === "success") {
          return NextResponse.json(
            {
              status: "success",
              __NS_sig3: parsedOutput.__NS_sig3,
            },
            { status: 200 }
          )
        } else {
          return NextResponse.json(
            {
              status: "error",
              __NS_sig3: null,
              message: parsedOutput.message || "sigi3 计算失败",
            },
            { status: 500 }
          )
        }
      } catch (parseError) {
        console.error("解析 Python 输出失败:", parseError)
        console.error("Python 输出内容:", output)
        return NextResponse.json(
          {
            status: "error",
            __NS_sig3: null,
            message: "解析 sigi3 结果失败",
          },
          { status: 500 }
        )
      }
    } catch (execError: any) {
      if (execError.killed || execError.signal === "SIGTERM") {
        return NextResponse.json(
          {
            status: "error",
            __NS_sig3: null,
            message: "请求超时",
          },
          { status: 500 }
        )
      }

      console.error("执行 Python 脚本失败:", execError)
      return NextResponse.json(
        {
          status: "error",
          __NS_sig3: null,
          message: `sigi3 计算失败: ${execError.message || "未知错误"}`,
        },
        { status: 500 }
      )
    }
  } catch (error) {
    console.error("API 接口错误:", error)
    return NextResponse.json(
      {
        status: "error",
        __NS_sig3: null,
        message: "服务器内部错误",
      },
      { status: 500 }
    )
  }
}

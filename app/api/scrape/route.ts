import { NextRequest, NextResponse } from "next/server"
import { exec } from "child_process"
import { promisify } from "util"

const execAsync = promisify(exec)

export async function POST(req: NextRequest) {
  try {
    const body = await req.json()
    const { url, selector } = body

    if (!url || !selector) {
      return NextResponse.json(
        {
          status: "error",
          data: [],
          message: "缺少必要参数：url 和 selector",
        },
        { status: 400 }
      )
    }

    // 调用 Python 脚本执行爬虫
    const pythonScript = "scripts/scraper.py"
    const command = `python ${pythonScript} "${url}" "${selector}"`

    try {
      const { stdout, stderr } = await execAsync(command, {
        timeout: 30000, // 30秒超时
        maxBuffer: 1024 * 1024 * 10, // 10MB 缓冲区
      })

      if (stderr) {
        console.error("Python 脚本错误:", stderr)
        return NextResponse.json(
          {
            status: "error",
            data: [],
            message: "爬虫执行失败",
          },
          { status: 500 }
        )
      }

      // 解析 Python 脚本输出的 JSON
      const result = JSON.parse(stdout)

      if (result.status === "success") {
        return NextResponse.json(
          {
            status: "success",
            data: result.data || [],
          },
          { status: 200 }
        )
      } else {
        return NextResponse.json(
          {
            status: "error",
            data: [],
            message: result.message || "爬虫执行失败",
          },
          { status: 500 }
        )
      }
    } catch (execError: any) {
      if (execError.killed || execError.signal === "SIGTERM") {
        return NextResponse.json(
          {
            status: "error",
            data: [],
            message: "请求超时",
          },
          { status: 500 }
        )
      }

      console.error("执行 Python 脚本失败:", execError)
      return NextResponse.json(
        {
          status: "error",
          data: [],
          message: "爬虫执行失败",
        },
        { status: 500 }
      )
    }
  } catch (error) {
    console.error("API 接口错误:", error)
    return NextResponse.json(
      {
        status: "error",
        data: [],
        message: "服务器内部错误",
      },
      { status: 500 }
    )
  }
}

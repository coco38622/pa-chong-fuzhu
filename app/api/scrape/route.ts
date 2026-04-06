import { NextRequest, NextResponse } from "next/server"
import { exec } from "child_process"
import { promisify } from "util"
import { getServerSession } from "next-auth"
import { PrismaClient } from "@prisma/client"
import { authOptions } from "@/lib/auth"

const execAsync = promisify(exec)
const prisma = new PrismaClient()

export async function POST(req: NextRequest) {
  try {
    const session = await getServerSession(authOptions)
    
    // Check credits for authenticated users
    if (session?.user?.email) {
      const user = await prisma.user.findUnique({
        where: { email: session.user.email },
        select: { creditsRemaining: true, subscriptionStatus: true },
      })

      if (user && user.creditsRemaining <= 0) {
        return NextResponse.json(
          {
            status: "error",
            data: [],
            message: "额度不足，请前往订阅升级",
            code: "INSUFFICIENT_CREDITS",
          },
          { status: 402 }
        )
      }
    }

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

    let result: any = null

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
      result = JSON.parse(stdout)

      if (result.status !== "success") {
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

    // Deduct credit on successful scrape
    if (session?.user?.email) {
      await prisma.user.update({
        where: { email: session.user.email },
        data: {
          creditsRemaining: { decrement: 1 },
        },
      }).catch(err => console.error('Failed to deduct credit:', err))
    }

    return NextResponse.json(
      {
        status: "success",
        data: result.data || [],
      },
      { status: 200 }
    )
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

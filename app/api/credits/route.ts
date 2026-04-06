import { NextRequest, NextResponse } from 'next/server';
import { getServerSession } from 'next-auth';
import { PrismaClient } from '@prisma/client';
import { authOptions } from '@/lib/auth';

const prisma = new PrismaClient();

// GET: Get current user credits
export async function GET() {
  try {
    const session = await getServerSession(authOptions);
    
    if (!session?.user?.email) {
      return NextResponse.json({ error: 'Unauthorized' }, { status: 401 });
    }

    const user = await prisma.user.findUnique({
      where: { email: session.user.email },
      select: {
        creditsRemaining: true,
        subscriptionStatus: true,
        subscriptionPlan: true,
        subscriptionEndsAt: true,
      },
    });

    if (!user) {
      return NextResponse.json({ error: 'User not found' }, { status: 404 });
    }

    return NextResponse.json({
      credits: user.creditsRemaining,
      status: user.subscriptionStatus || 'free',
      plan: user.subscriptionPlan || 'free',
      expiresAt: user.subscriptionEndsAt,
    });
  } catch (error) {
    console.error('Get credits error:', error);
    return NextResponse.json({ error: 'Failed to get credits' }, { status: 500 });
  }
}

// POST: Add credits (admin only, for manual top-ups)
export async function POST(request: NextRequest) {
  try {
    const session = await getServerSession(authOptions);
    
    if (!session?.user?.email) {
      return NextResponse.json({ error: 'Unauthorized' }, { status: 401 });
    }

    const { amount, code } = await request.json();

    // Simple coupon code system
    const coupons: Record<string, number> = {
      'FREE10': 10,
      'FREETIME': 20,
      'TEST123': 5,
    };

    if (code && coupons[code.toUpperCase()]) {
      const addAmount = coupons[code.toUpperCase()];
      const updated = await prisma.user.update({
        where: { email: session.user.email },
        data: {
          creditsRemaining: { increment: addAmount },
        },
      });
      return NextResponse.json({ 
        success: true, 
        message: `Added ${addAmount} credits!`,
        newBalance: updated.creditsRemaining 
      });
    }

    // Direct amount (for testing/admin)
    if (amount && process.env.NODE_ENV === 'development') {
      await prisma.user.update({
        where: { email: session.user.email },
        data: {
          creditsRemaining: { increment: amount },
        },
      });
      return NextResponse.json({ success: true, message: `Added ${amount} credits!` });
    }

    return NextResponse.json({ error: 'Invalid code or amount' }, { status: 400 });
  } catch (error) {
    console.error('Add credits error:', error);
    return NextResponse.json({ error: 'Failed to add credits' }, { status: 500 });
  }
}

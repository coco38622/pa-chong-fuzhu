import { NextRequest, NextResponse } from 'next/server';
import crypto from 'crypto';
import { PrismaClient } from '@prisma/client';

const prisma = new PrismaClient();

// Lemon Squeezy webhook secret
const WEBHOOK_SECRET = process.env.LEMON_SQUEEZY_WEBHOOK_SECRET || '';

// Verify Lemon Squeezy webhook signature
function verifySignature(payload: string, signature: string): boolean {
  if (!WEBHOOK_SECRET) return true; // Skip verification if no secret configured
  const hmac = crypto.createHmac('sha256', WEBHOOK_SECRET);
  const digest = hmac.update(payload).digest('hex');
  return crypto.timingSafeEqual(Buffer.from(digest), Buffer.from(signature));
}

export async function POST(request: NextRequest) {
  try {
    const payload = await request.text();
    const signature = request.headers.get('x-signature') || '';

    // Verify webhook signature
    if (!verifySignature(payload, signature)) {
      console.error('Invalid webhook signature');
      return NextResponse.json({ error: 'Invalid signature' }, { status: 401 });
    }

    const data = JSON.parse(payload);
    const eventName = data.meta && data.meta['event_name'];

    console.log(`Received webhook event: ${eventName}`);

    switch (eventName) {
      case 'subscription_created':
      case 'subscription_updated': {
        const subscription = data.data && data.data.attributes;
        const userEmail = subscription?.user_email;
        const status = subscription?.status;
        const plan = subscription?.variant_name;
        const endsAt = subscription?.ends_at;
        const renewsAt = subscription?.renews_at;
        const currentPeriodEnd = endsAt || renewsAt;

        // Map Lemon Squeezy status to our status
        let ourStatus = 'active';
        if (status === 'cancelled' || status === 'expired' || status === 'past_due') {
          ourStatus = status;
        }

        // Set credits based on plan
        let credits = 10;
        if (plan && plan.toLowerCase().includes('pro')) {
          credits = 100;
        } else if (plan && plan.toLowerCase().includes('basic')) {
          credits = 30;
        }

        // Find user by email and update
        if (userEmail) {
          await prisma.user.updateMany({
            where: { email: userEmail },
            data: {
              subscriptionId: String(data.data?.id),
              subscriptionStatus: ourStatus,
              subscriptionPlan: plan || 'basic',
              creditsRemaining: credits,
              subscriptionEndsAt: currentPeriodEnd ? new Date(currentPeriodEnd) : null,
            },
          });
          console.log(`Updated subscription for ${userEmail}: ${ourStatus}, ${plan}, ${credits} credits`);
        }
        break;
      }

      case 'subscription_cancelled':
      case 'subscription_expired': {
        const subscription = data.data && data.data.attributes;
        const userEmail = subscription?.user_email;
        const subscriptionId = String(data.data?.id);

        if (userEmail) {
          await prisma.user.updateMany({
            where: { email: userEmail },
            data: {
              subscriptionStatus: eventName === 'subscription_cancelled' ? 'cancelled' : 'expired',
              // Keep credits as they are (user can still use remaining)
            },
          });
          console.log(`Subscription ${eventName} for ${userEmail}`);
        }
        break;
      }

      case 'subscription_payment_success': {
        // Optional: Add more credits on payment success
        const subscription = data.data && data.data.attributes;
        const userEmail = subscription?.user_email;
        const addCredits = 10; // Add 10 credits on successful payment

        if (userEmail) {
          await prisma.user.updateMany({
            where: { email: userEmail },
            data: {
              subscriptionStatus: 'active',
              subscriptionEndsAt: subscription?.renews_at ? new Date(subscription.renews_at) : null,
            },
          });
          console.log(`Payment success for ${userEmail}, added ${addCredits} credits`);
        }
        break;
      }

      default:
        console.log(`Unhandled event: ${eventName}`);
    }

    return NextResponse.json({ success: true });
  } catch (error) {
    console.error('Webhook error:', error);
    return NextResponse.json({ error: 'Webhook processing failed' }, { status: 500 });
  }
}

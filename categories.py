from dataclasses import dataclass


@dataclass
class Category:
    name: str
    description: str
    query: str
    emoji: str


# All queries include -has:attachment to skip emails with files worth keeping.
# Gmail search operators: https://support.google.com/mail/answer/7190
CATEGORIES: list[Category] = [
    Category(
        name="Promotions & Marketing",
        description="Sales, deals, ads, and marketing blasts",
        emoji="🛍️",
        query=(
            "category:promotions -has:attachment"
        ),
    ),
    Category(
        name="Newsletters & Digests",
        description="Subscription newsletters, digests, and roundups",
        emoji="📰",
        query=(
            "(unsubscribe OR \"email preferences\" OR \"manage subscription\" OR digest OR newsletter) "
            "-has:attachment -in:sent -in:drafts"
        ),
    ),
    Category(
        name="Social Media Notifications",
        description="Alerts from Facebook, Instagram, LinkedIn, Twitter/X, TikTok, Reddit, YouTube",
        emoji="📱",
        query=(
            "(from:facebookmail.com OR from:instagram.com OR from:linkedin.com "
            "OR from:twitter.com OR from:x.com OR from:tiktok.com OR from:reddit.com "
            "OR from:youtube.com OR from:notify.twitter.com) "
            "-has:attachment"
        ),
    ),
    Category(
        name="Order & Shipping Updates",
        description="Automated order confirmations and shipping status emails",
        emoji="📦",
        query=(
            "(\"your order\" OR \"order confirmation\" OR \"order shipped\" OR \"out for delivery\" "
            "OR \"delivered\" OR \"tracking number\" OR \"shipment\") "
            "-has:attachment -in:sent"
        ),
    ),
    Category(
        name="App & Service Notifications",
        description="Automated alerts from GitHub, Jira, Slack, Notion, Trello, etc.",
        emoji="🔔",
        query=(
            "(from:notifications@github.com OR from:noreply@github.com OR from:jira OR "
            "from:trello.com OR from:slack.com OR from:notion.so OR from:asana.com) "
            "-has:attachment"
        ),
    ),
    Category(
        name="Deals, Coupons & Offers",
        description="Discount codes, flash sales, and limited-time offers",
        emoji="🏷️",
        query=(
            "(\"% off\" OR \"coupon\" OR \"promo code\" OR \"flash sale\" OR \"limited time offer\" "
            "OR \"exclusive deal\" OR \"save today\") "
            "-has:attachment -in:sent"
        ),
    ),
    Category(
        name="Account & Security Alerts",
        description="Login notifications, password resets, and routine account activity",
        emoji="🔐",
        query=(
            "(\"sign-in\" OR \"signed in\" OR \"login attempt\" OR \"new login\" "
            "OR \"password reset\" OR \"verify your email\" OR \"confirm your email\" "
            "OR \"account activity\") "
            "-has:attachment -in:sent"
        ),
    ),
    Category(
        name="Survey & Feedback Requests",
        description="Post-purchase surveys, NPS requests, and feedback emails",
        emoji="📋",
        query=(
            "(\"take our survey\" OR \"share your feedback\" OR \"rate your experience\" "
            "OR \"how did we do\" OR \"tell us what you think\" OR \"NPS\") "
            "-has:attachment -in:sent"
        ),
    ),
    Category(
        name="Automated System Emails",
        description="noreply, donotreply, and other automated system senders",
        emoji="🤖",
        query=(
            "(from:noreply OR from:no-reply OR from:donotreply OR from:do-not-reply "
            "OR from:automated OR from:mailer-daemon) "
            "-has:attachment -in:sent -in:drafts"
        ),
    ),
    Category(
        name="Event & Webinar Invites",
        description="Invitations to webinars, online events, and virtual conferences",
        emoji="📅",
        query=(
            "(\"register now\" OR \"join our webinar\" OR \"you're invited\" OR \"free webinar\" "
            "OR \"upcoming event\" OR \"virtual event\") "
            "-has:attachment -in:sent"
        ),
    ),
]

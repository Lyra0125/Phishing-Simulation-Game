"""
Sample Data

Contains sample data used during application initialization
"""

from typing import Dict, List, Any

def get_admin_user() -> Dict[str, str]:
    """
    Returns default admin user information
    """
    return {
        "username": "admin",
        "email": "admin@example.com", 
        "password": "adminpassword"
    }


def get_sample_levels() -> List[Dict[str, Any]]:
    """
    Returns sample level data, including emails
    """
    return [
        {
            "name": "Beginner Challenge",
            "description": "Learn to identify phishing emails with obvious characteristics.",
            "order": 1,
            "trick_summary": "The Beginner Challenge focuses on the most common phishing email characteristics: including suspicious sender addresses (such as spelling errors), email subjects containing urgent or threatening language, and requests in the body to click suspicious links or provide personal information. Always be vigilant about these signals.",
            "emails": [
                {
                    "sender": "security@g00gle.com",
                    "subject": "Your account has been locked",
                    "content": "Dear User,\n\nWe detected unusual activity on your account. To protect your account security, we have temporarily locked your account.\n\nPlease click the following link to re-verify your identity:\n[Re-verify](http://fake-google.com/verify)\n\nIf not processed immediately, your account will be permanently locked within 24 hours.\n\nGoogle Security Team",
                    "is_phishing": True,
                    "phishing_clue": "Sender domain spelling error: g00gle.com (should be google.com), and link points to suspicious website."
                },
                {
                    "sender": "newsletter@company.com",
                    "subject": "This Week's News Briefing",
                    "content": "Dear User,\n\nThank you for subscribing to our weekly newsletter. Here are this week's hot news items:\n\n1. Company launches new product\n2. Industry trend analysis\n3. User feedback survey\n\nIf you have any questions, please reply to this email.\n\nBest regards,\nCompany Team",
                    "is_phishing": False
                },
                {
                    "sender": "service@arnaz0n.com",
                    "subject": "Your order shipping notification",
                    "content": "Dear Customer,\n\nThank you for shopping on Amazon! Your order #12345 has been shipped.\n\nDue to system upgrades, we need you to confirm your shipping address. Please click the following link to confirm:\n[Confirm Address](http://amazon-verify.net/address)\n\nIf not confirmed, your package may be returned.\n\nAmazon Customer Service",
                    "is_phishing": True,
                    "phishing_clue": "Sender domain spelling error: arnaz0n.com (should be amazon.com), and link points to non-official website."
                },
                {
                    "sender": "info@weather.com",
                    "subject": "Today's Weather Forecast",
                    "content": "Good morning!\n\nToday's weather forecast:\n- Temperature: 25°C\n- Weather: Sunny\n- Humidity: 45%\n- Wind speed: 10km/h\n\nHave a great day!\n\nWeather.com Team",
                    "is_phishing": False
                },
                {
                    "sender": "notifications@faceb00k.com",
                    "subject": "You have 5 unread messages",
                    "content": "Hello,\n\nYour Facebook account has 5 unread messages and 3 friend requests.\n\nPlease click the following link to view:\n[View Messages](http://faceb00k-login.com)\n\nIf you haven't logged in recently, please handle this promptly to avoid missing important notifications.\n\nFacebook Team",
                    "is_phishing": True,
                    "phishing_clue": "The letter 'o' in the sender domain is replaced with '0' (faceb00k.com instead of facebook.com); link points to phishing website."
                },
                {
                    "sender": "help@ebay.com",
                    "subject": "eBay Shopping Tips",
                    "content": "Dear eBay User,\n\nHere are this month's popular product recommendations:\n\n1. Electronics special offers\n2. Home goods discounts\n3. Collectibles auctions\n\nLog into your account to see more personalized recommendations.\n\nThank you!\neBay Shopping Team",
                    "is_phishing": False
                }
            ]
        },
        {
            "name": "Intermediate Challenge",
            "description": "Identify better disguised phishing emails.",
            "order": 2,
            "trick_summary": "The emails in the Intermediate Challenge are more cleverly disguised. You need to pay attention not only to spelling errors, but also to whether the overall 'tone' of the email is professional, the true destination of links (hover to check), and attempts to trick you into taking action using greed or fear psychology (such as winning prizes, account risks).",
            "emails": [
                {
                    "sender": "support@microsft.com",
                    "subject": "Your Microsoft account needs updating",
                    "content": "Dear Customer,\n\nTo comply with our new security policy, all users must update their account information. Please visit our security portal to update your information:\n[Update Link](http://microsft-security-portal.com)\n\nThank you for your cooperation.\n\nMicrosoft Support",
                    "is_phishing": True,
                    "phishing_clue": "Sender domain spelling error: microsft.com (should be microsoft.com), uses security policy updates as an excuse to induce clicking."
                },
                {
                    "sender": "orders@amazon.com",
                    "subject": "Your Amazon order confirmation #123-4567890",
                    "content": "Hello,\n\nThank you for shopping on Amazon! Your order #123-4567890 has been confirmed and is expected to arrive within 3-5 business days.\n\nYou can check your order status anytime: [View Order](https://www.amazon.com/orders)\n\nThank you!",
                    "is_phishing": False
                },
                {
                    "sender": "payment-confirm@paypa1-service.com",
                    "subject": "Your payment has been processed",
                    "content": "Dear User,\n\nWe have processed your payment:\n- Amount: $499.99\n- Recipient: Digital Electronics Store\n- Date: November 30, 2023\n\nIf you don't recognize this transaction, please click the following link to cancel:\n[Cancel Transaction](https://secure.paypa1-refunds.com)\n\nPlease process within 24 hours, otherwise refunds cannot be processed.\n\nPayPal Team",
                    "is_phishing": True,
                    "phishing_clue": "The letter 'l' in the sender domain is replaced with the number '1', and the domain structure is incorrect (should be paypal.com instead of paypa1-service.com); creates urgency requiring immediate action."
                },
                {
                    "sender": "newsletter@spotify.com",
                    "subject": "This Week's Music Recommendations",
                    "content": "Hi!\n\nBased on your music preferences, we recommend the following playlists:\n\n1. Weekend relaxation tracks\n2. Work productivity boost\n3. New song premieres\n\nOpen the Spotify app to see complete recommendations.\n\nEnjoy the wonderful music!\nSpotify Team",
                    "is_phishing": False
                },
                {
                    "sender": "security@bankofamerica-secure.com",
                    "subject": "Important: Unusual activity on your bank account",
                    "content": "Dear Customer,\n\nWe detected unusual activity on your account, possibly unauthorized transactions.\n\nTo protect your funds, please immediately confirm your identity:\n[Confirm Identity](https://bankofamerica-secure-login.com/verify)\n\nIf this was not your operation, please ignore this email and contact our customer service hotline.\n\nBank of America Security Team",
                    "is_phishing": True,
                    "phishing_clue": "The sender domain 'bankofamerica-secure.com' is not Bank of America's official domain, the correct one should be 'bankofamerica.com'; link points to non-official website and attempts to create urgency."
                },
                {
                    "sender": "news@nytimes.com",
                    "subject": "New York Times: Daily Headlines",
                    "content": "Today's Headlines:\n\n1. Global economic development trend analysis\n2. Latest breakthroughs in technology industry\n3. Health and lifestyle special feature\n\nTo read the complete report, please visit our website:\n[New York Times](https://www.nytimes.com)\n\nThank you for your subscription!",
                    "is_phishing": False
                },
                {
                    "sender": "lottery@prize-notification.com",
                    "subject": "Congratulations! You've won a $1 million grand prize",
                    "content": "Dear Lucky Winner,\n\nCongratulations! Your email address was randomly selected in our annual lottery event and you've won a $1 million grand prize!\n\nTo claim your prize, please fill out the following form:\n[Claim Prize](http://prize-claim-center.com/form)\n\nYou need to pay a $500 processing fee to complete the prize distribution process.\n\nPlease reply within 48 hours, otherwise the prize will be allocated to the next winner.\n\nInternational Lottery Administration",
                    "is_phishing": True,
                    "phishing_clue": "Typical lottery scam email, requiring payment of processing fees to claim the prize, and both sender domain and links are untrustworthy; any request for advance payment to claim prizes is a scam."
                }
            ]
        },
        {
            "name": "Advanced Challenge",
            "description": "Face highly sophisticated phishing emails.",
            "order": 3,
            "trick_summary": "The phishing emails in the Advanced Challenge are almost indistinguishable from real emails. The key lies in the details: subtle differences in sender email addresses, whether the email mentions 'new processes' never mentioned through official channels, and whether the copyright information in the email footer is complete and correct. When dealing with such emails, the best strategy is to verify through official websites or apps rather than clicking anything directly in the email.",
            "emails": [
                {
                    "sender": "paypal-service@paypa1.com",
                    "subject": "Your account needs verification",
                    "content": "Dear User,\n\nWe detected some suspicious activity on your account recently. To ensure your account security, we need you to verify your identity.\n\nPlease click the link below to verify your account:\n[Verify My Account](https://secure-paypal.verification-center.com)\n\nIf you don't complete this operation within 48 hours, your account may be restricted.\n\nPayPal Security Team\n© 2023 PayPal, Inc. All rights reserved.",
                    "is_phishing": True,
                    "phishing_clue": "The letter 'l' in the sender domain is replaced with the number '1' (paypa1 instead of paypal); link points to non-official domain, not paypal.com."
                },
                {
                    "sender": "account-security@apple.com",
                    "subject": "Your Apple ID has been logged into on a new device",
                    "content": "Dear Apple User,\n\nYour Apple ID was just logged into on a new iPhone device.\n\nDevice model: iPhone 13 Pro\nLogin time: August 15, 2023 14:30\nLocation: Beijing, China\n\nIf this wasn't your operation, please immediately click the following link to protect your account:\n[Protect My Account](https://appleid-verify.com/secure)\n\nBest regards,\nApple Security Team",
                    "is_phishing": True,
                    "phishing_clue": "Although the sender domain looks correct, the link points to a non-Apple official domain (appleid-verify.com). Apple doesn't ask you to handle security issues through links in emails, but requires you to directly visit appleid.apple.com."
                },
                {
                    "sender": "support@dropbox.com",
                    "subject": "Your shared document has been updated",
                    "content": "Hello,\n\nYour team member has updated the shared document.\n\nDocument name: Q3 Financial Report.docx\nUpdate time: September 15, 2023 10:45\n\n[View Update](https://www.dropbox.com/documents/shared/finance)\n\nIf you cannot access this link, please copy the following URL to your browser address bar:\nhttps://www.dropbox.com/documents/shared/finance\n\nDropbox Team\n© 2023 Dropbox, Inc., All rights reserved.",
                    "is_phishing": False
                },
                {
                    "sender": "noreply@netfl1x.com",
                    "subject": "Your Netflix account payment failed",
                    "content": "Dear Member,\n\nWe were unable to process your latest Netflix subscription payment. Your account will be suspended in 24 hours.\n\nTo avoid service interruption, please update your payment information:\n[Update Payment Method](https://accounts-netflix.secureupdate.com)\n\nIf you have any questions, please contact customer service.\n\nNetflix Team\n© 2023 Netflix, Inc. All rights reserved.",
                    "is_phishing": True,
                    "phishing_clue": "The letter 'i' in the sender domain is replaced with the number '1' (netfl1x instead of netflix); link points to non-official domain, not netflix.com."
                },
                {
                    "sender": "notifications@linkedin.com",
                    "subject": "You have 5 new job recommendations",
                    "content": "Hello,\n\nBased on your professional background and preferences, we found 5 new job opportunities for you:\n\n1. Senior Product Manager - Tech Company\n2. Marketing Director - E-commerce\n3. UX Designer - Software Development\n\nView all recommendations and apply:\n[View Job Opportunities](https://www.linkedin.com/jobs/view/)\n\nLinkedIn Career Team\n© 2023 LinkedIn Corporation, All rights reserved.",
                    "is_phishing": False
                },
                {
                    "sender": "service@dhl-express.com",
                    "subject": "Your DHL package has been delayed",
                    "content": "Dear Customer,\n\nYour package (tracking number: DHL7823456901) encountered issues during delivery and requires you to confirm your shipping address.\n\nTo ensure your package can be delivered smoothly, please confirm your details through the following link:\n[Confirm Shipping Information](https://dhl-tracking-update.com/verify)\n\nIf you don't confirm immediately, the package will be returned to the sender.\n\nDHL Express Team\n© 2023 DHL International GmbH",
                    "is_phishing": True,
                    "phishing_clue": "Although the sender domain looks official, real DHL emails come from dhl.com; link points to non-official website dhl-tracking-update.com; email attempts to create urgency."
                },
                {
                    "sender": "no-reply@zoom.us",
                    "subject": "Zoom meeting recording is ready",
                    "content": "Hello,\n\nYour Zoom meeting \"Project Discussion\" recording content is now available for viewing.\n\nMeeting date: October 18, 2023\nDuration: 58 minutes\n\nYou can view and download the meeting recording through the following link:\n[View Meeting Recording](https://zoom.us/rec/share/)\n\nZoom Team\n© 2023 Zoom Video Communications, Inc. All rights reserved.",
                    "is_phishing": False
                }
            ]
        },
        {
            "name": "Expert Challenge",
            "description": "Identify top-tier, nearly indistinguishable phishing attacks.",
            "order": 4,
            "trick_summary": "The Expert Challenge simulates targeted 'spear phishing' attacks. Such emails may contain your real name or related information, making them extremely deceptive. The key to identification is 'source verification': even if an email looks completely normal, if it asks you to perform sensitive operations (such as changing passwords, transferring money), always verify its authenticity through a completely independent, trusted channel (such as official apps, official website links in browser bookmarks) rather than trusting the email itself.",
            "emails": [
                {
                    "sender": "hr@your-company.com",
                    "subject": "Employee benefits policy update - confirmation required",
                    "content": "Dear Employee,\n\nOur company recently updated the employee benefits policy. To ensure you can enjoy all benefits, please confirm in the system that you have read the new policy.\n\nPlease use your company account to log into the following link to confirm:\n[Confirm Policy Update](https://hr-portal.your-company-verify.com)\n\nIf you have any questions, please reply to this email or contact the HR department.\n\nBest regards,\nHuman Resources Department",
                    "is_phishing": True,
                    "phishing_clue": "Although the sender address matches the company domain, the link domain is different from the company's official domain (your-company-verify.com instead of your-company.com). This is an advanced 'spear phishing' attack targeting specific company employees."
                },
                {
                    "sender": "security-alerts@gmail.com",
                    "subject": "Google Security Alert - Account recovery options updated",
                    "content": "Hello,\n\nWe detected that your Google account's recovery email address has been changed.\n\nChange time: October 12, 2023 18:23 (UTC+8)\nDevice used: Windows PC\nApproximate location: Shanghai, China\n\nIf this was a change you made, no action is required.\n\nIf this wasn't your operation, please log into your Google account as soon as possible and review your security settings: https://myaccount.google.com/security\n\nGoogle Account Team",
                    "is_phishing": False
                },
                {
                    "sender": "customercare@bank-of-china.secure-login.com",
                    "subject": "【Important】Your bank account security warning",
                    "content": "Dear Customer:\n\nWe detected unusual login attempts on your account. To protect your account security, please immediately verify your identity information.\n\nPlease click the following link to enter the security verification page:\n[Verify Identity](https://secure-login.com/bank-of-china/verify)\n\nIf this wasn't your operation, please ignore this email and contact our customer service hotline: 400-888-8888\n\nBank of China Customer Service Center",
                    "is_phishing": True,
                    "phishing_clue": "The sender address uses a compound domain (bank-of-china.secure-login.com) instead of the official domain (boc.cn), which is an advanced domain spoofing technique. Legitimate banks never ask for identity verification through email links."
                },
                {
                    "sender": "it-support@company-name.com",
                    "subject": "Urgent: Company VPN access credentials reset",
                    "content": "Dear Colleague:\n\nDue to security vulnerabilities we recently detected, the IT department is updating all employees' VPN access credentials.\n\nAs part of security measures, please use the following link to reset your VPN password before the end of today:\n[Reset VPN Password](https://company-name-vpn.security-update.net)\n\nThis link will expire in 24 hours. If you have any questions, please contact the IT support department.\n\nThank you for your cooperation!\nIT Support Team",
                    "is_phishing": True,
                    "phishing_clue": "Although the email seems to come from the company IT department, the link points to a suspicious domain (security-update.net) rather than the company's official domain; IT departments generally don't handle internal system password resets through external links."
                },
                {
                    "sender": "no-reply@amazon.com",
                    "subject": "Your order #203-7654321-1234567 has been shipped",
                    "content": "Hello,\n\nYour order has been shipped from our warehouse and is expected to arrive on December 12, 2023.\n\nOrder number: #203-7654321-1234567\nShipping information: Amazon Logistics (AMZL_US)\nTracking number: TBA45678901234\n\nView order details and track package:\n[View Order Status](https://www.amazon.com/gp/css/order-details)\n\nThank you for shopping on Amazon!\n\n© 1996-2023, Amazon.com, Inc. or its affiliates",
                    "is_phishing": False
                },
                {
                    "sender": "notification@docusign.net",
                    "subject": "Financial contract waiting for your signature - please process promptly",
                    "content": "Dear Partner,\n\nYou have an important financial contract that needs to be signed. Please complete the signing within 72 hours.\n\nDocument name: 2023-Q4 Financial Agreement\nSender: Finance Department\nDue date: December 15, 2023\n\nClick the following link to view and sign the document:\n[View Document](https://docusign-secure.contract-sign.com/view)\n\nIf you have any questions, please reply directly to this email.\n\nDocuSign Electronic Signature Service\n© DocuSign Inc. 2023",
                    "is_phishing": True,
                    "phishing_clue": "Although the sender domain (docusign.net) seems correct, the link points to a fake website (docusign-secure.contract-sign.com). Real DocuSign emails link to docusign.com or docusign.net domains."
                },
                {
                    "sender": "reservations@marriott.com",
                    "subject": "Your hotel booking confirmation #MR123456789",
                    "content": "Dear Member,\n\nThank you for choosing Marriott Hotels. Your booking has been confirmed:\n\nBooking number: MR123456789\nHotel: Shanghai Jing'an Marriott Hotel\nCheck-in date: December 20, 2023\nCheck-out date: December 22, 2023\nRoom type: Deluxe King Room\n\nYou can manage your booking through the following link:\n[Manage Booking](https://www.marriott.com/reservation/lookup.mi)\n\nLooking forward to your visit!\n\n© 2023 Marriott International, Inc. All rights reserved.",
                    "is_phishing": False
                }
            ]
        },
        {
            "name": "Social Media Phishing Challenge",
            "description": "Identify phishing attacks targeting social media and popular apps.",
            "order": 5,
            "trick_summary": "Social media phishing attacks exploit people's trust in popular platforms, often imitating notifications, friend requests, or trending activities. Such attacks are particularly dangerous because social media accounts are often linked to our personal information, social circles, and other accounts. Pay special attention to any emails asking you to re-login, verify accounts, or participate in unusual promotional activities, and develop the habit of checking notifications directly through official apps.",
            "emails": [
                {
                    "sender": "notifications@wechat-security.com",
                    "subject": "【WeChat Security Center】Unusual login detected on your account",
                    "content": "Dear WeChat User:\n\nWe detected that your WeChat account was logged into on a new device on November 28, 2023, located in Guangzhou.\n\nIf this wasn't your operation, your account may have been compromised. Please immediately click the link below to reset your password:\n[Reset Password](https://wechat-account-verify.com/reset)\n\nTo protect your account security, please complete verification within 24 hours.\n\nWeChat Security Team",
                    "is_phishing": True,
                    "phishing_clue": "WeChat official doesn't send account security notifications via email, and the sender domain 'wechat-security.com' is not WeChat's official domain. Regular WeChat security notifications are pushed directly within the app."
                },
                {
                    "sender": "no-reply@douyin.com",
                    "subject": "Your Douyin video received official recommendation",
                    "content": "Congratulations!\n\nYour recently uploaded video \"Life Hacks\" has been officially recommended by Douyin and has the opportunity to receive traffic support.\n\nTo ensure you can receive recommendation traffic and related benefits, please complete creator identity verification within 24 hours:\n[Complete Verification](https://douyin-creator-verify.net)\n\nThank you for your support of the Douyin platform!\n\nDouyin Creator Center",
                    "is_phishing": True,
                    "phishing_clue": "Although the sender seems to come from Douyin official, the link domain 'douyin-creator-verify.net' is not the official domain. Douyin official notifications are sent within the app and don't require identity verification through external links."
                },
                {
                    "sender": "security@accounts.tiktok.com",
                    "subject": "TikTok Security: New Login Alert",
                    "content": "Hi TikTok User,\n\nWe noticed a new login to your TikTok account from a device in Singapore on November 27, 2023.\n\nDevice: iPhone 14\nLocation: Singapore\nTime: 15:42 SGT\n\nIf this wasn't you, please secure your account immediately by clicking here: https://www.tiktok.com/account/security\n\nIf this was you, you can ignore this message.\n\nTikTok Security Team",
                    "is_phishing": False
                },
                {
                    "sender": "team@linkedin-mail.com",
                    "subject": "You have 5 unread messages and 3 new job recommendations",
                    "content": "Hello,\n\nYour LinkedIn account has the following updates:\n- 5 unread messages\n- 3 new jobs matching your skills\n- 8 new users viewed your resume\n\nTo view details and reply to messages, click here:\n[View LinkedIn Updates](https://linkedin-profile-view.com/secure/messages)\n\nStaying connected is crucial for your career development!\n\nLinkedIn Professional Team",
                    "is_phishing": True,
                    "phishing_clue": "The sender domain 'linkedin-mail.com' is not a domain used by LinkedIn official, the official should be 'linkedin.com' or 'email.linkedin.com'. The link also points to a non-official website 'linkedin-profile-view.com'."
                },
                {
                    "sender": "noreply@instagram.email",
                    "subject": "Instagram: Your account has been reported for violations",
                    "content": "Dear Instagram User,\n\nWe received multiple reports about your account violating community guidelines. Your account faces the risk of permanent suspension.\n\nIf you believe this is an error, please submit an appeal within 48 hours through the following link:\n[Submit Appeal](https://instagram-appeal-center.com)\n\nIf not processed promptly, your account will be permanently deleted.\n\nInstagram Support Team",
                    "is_phishing": True,
                    "phishing_clue": "Instagram official doesn't notify account violations in this way, and both the sender domain and appeal link are not official domains. Such emails exploit users' fear of account suspension to induce clicking."
                },
                {
                    "sender": "info@xiaohongshu.com",
                    "subject": "Congratulations on receiving Xiaohongshu brand collaboration opportunity",
                    "content": "Dear Xiaohongshu Creator,\n\nCongratulations! Based on your high-quality content performance, you have been selected to participate in our brand collaboration program.\n\nA well-known cosmetics brand hopes to collaborate with you to promote their new product line, with a budget of ¥8,000-15,000.\n\nPlease click the following link to view details and confirm your participation:\n[View Collaboration Details](https://xiaohongshu-brands.com/collab/register)\n\nPlease confirm within 3 days, otherwise the spot will be given to other creators.\n\nXiaohongshu Brand Collaboration Team",
                    "is_phishing": True,
                    "phishing_clue": "Although the email subject is very tempting, while the sender domain seems official, the link points to a non-official website 'xiaohongshu-brands.com'. Xiaohongshu official collaboration invitations are sent through in-app private messages or officially verified emails, and don't require registration through suspicious links."
                },
                {
                    "sender": "no-reply@zhihu.com",
                    "subject": "Zhihu: Your answer received official recommendation",
                    "content": "Dear Zhihu User,\n\nCongratulations! Your answer to the question \"How to improve work efficiency?\" has been selected as an official recommended answer due to its professionalism and helpfulness.\n\nYour answer has received:\n- 5,243 views\n- 1,876 likes\n- Official recommendation mark\n\nTo view details and claim creator incentive rewards, please log into your Zhihu account:\n[View My Answer](https://www.zhihu.com/answer/detail)\n\nThank you for your contribution to the Zhihu community!\n\nZhihu Team",
                    "is_phishing": False
                },
                {
                    "sender": "support@bilibili.secure-account.com",
                    "subject": "【Bilibili】Your account may have security risks",
                    "content": "Dear Bilibili User:\n\nOur system detected unusual login behavior on your account recently, which may have been accessed by others. To protect your account security and virtual assets from loss, please immediately verify your identity and change your password.\n\nPlease verify your identity through the following link:\n[Verify Now](https://bilibili-account-protect.com/verify)\n\nIf you ignore this warning, your account may be restricted, and your membership status and coin balance may be affected.\n\nBilibili Security Center",
                    "is_phishing": True,
                    "phishing_clue": "The sender domain 'bilibili.secure-account.com' is a fake domain, not Bilibili's official domain. Bilibili official security notifications are pushed within the APP and don't require users to verify identity through email links."
                }
            ]
        }
    ] 
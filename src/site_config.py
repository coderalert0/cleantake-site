"""Everything about CleanTake that the site builder writes into pages: names, addresses and the facts list.
Facts come from the app itself (~/cleantake-app: README, code, project.yml): change them here when the app changes.
CleanTake is a working name and the app isn't on the App Store yet: no App Store ID, no prices."""
from datetime import date

BASE = "https://coderalert0.github.io/cleantake-site/"
PREFIX = "/cleantake-site/"
APP_ID = ""   # the App Store Connect Apple ID (digits), once the record exists
APP = f"https://apps.apple.com/us/app/id{APP_ID}" if APP_ID else ""
NAME = "CleanTake"
APP_NAME = "CleanTake: Cut Retakes and Pauses"
ACCENT = (18, 107, 120)   # #126B78, the app's accent teal
THEME = ("#f4f8f8", "#0a1214")   # browser bar colors, light and dark (style.css --bg)
CARD_BG = (244, 248, 248)
TERMS = "https://www.apple.com/legal/internet-services/itunes/dev/stdeula/"
UPDATED = "2026-12-10"
UPDATED_LONG = date.fromisoformat(UPDATED).strftime("%B %-d, %Y")
DEVICES = "For Mac (macOS 15 or later), iPhone and iPad (iOS 18 or later)"
OPERATING_SYSTEM = "macOS 15.0 or later, iOS 18.0 or later, iPadOS 18.0 or later"
TAGLINE = "The retake and pause remover for Mac, iPhone and iPad."
TAGLINE_LOWER = "the retake and pause remover for Mac, iPhone and iPad."
DISCLAIMER = "CleanTake isn't affiliated with Apple, YouTube, TikTok, Instagram or Facebook."
HOME_TITLE = "CleanTake: Cut Retakes and Pauses from Your Videos (Mac, iPhone, iPad)"
HOME_DESCRIPTION = ("Cut retakes, false starts and long pauses from talking videos. Review every cut, get captions, all on "
                    "your device. Coming soon for Mac, iPhone and iPad.")
SUMMARY = ("CleanTake is a video editing app for Mac, iPhone and iPad that removes retakes and long pauses from talking "
           "videos. It listens to the clips you recorded, keeps your last take of every line, removes false starts, "
           "doubled words and clips that start over, and brings pauses to the pace you choose. You review every cut, "
           "then export one video with captions, cleaned-up sound, an optional new background and the shapes social "
           "platforms want. Speech recognition runs on the device in English; there's no account and no server.")
STATUS = (f"On the App Store: {APP}" if APP else
          "Coming soon to the App Store (not yet available). Prices aren't set yet.")
NAV = [("Features", "how"), ("Review", "review"), ("Export", "export"), ("Questions", "faq")]
OG_ALT = "CleanTake, for Mac, iPhone and iPad: keep your best take and lose the retakes and long pauses"
CARD_LINES = ("Keep your best take,", "lose the retakes.")
CARD_SUB = ("Retake and pause remover for Mac, iPhone and iPad.", "On your device. No account.")
CTA = ("Talk, retake, and let CleanTake tidy it", "Your last take of every line, pauses at your pace, every cut yours to check. Coming soon to the App Store.")
GUIDE_ORDER = []
GUIDE_NOTE = "Guides summarize public sources."
CATEGORY = "MultimediaApplication"
FEATURE_LIST = ["Removes retakes: keeps your last take of every line", "Removes false starts, doubled words and clips that start over",
                "Cue word or clap to mark a redo", "Pause pace: Tight, Natural, Relaxed or custom",
                "Review every cut: listen, put back, use another take, drag its edges",
                "Script check by sound: lines missing from the edit", "Jump cuts hidden with alternating framing",
                "Sound finish: -14 LUFS loudness, sentence-end lift, Apple voice isolation", "Captions (.srt)",
                "Green screen or person cut-out with a new background", "Export for YouTube, Shorts, TikTok, Instagram and Facebook shapes",
                "Stories split into parts at pauses", "Mac: new recordings edited on their own from a folder or Photos",
                "Thumbnails from the edit's best moments", "On the device: no account, no server"]
OFFERS = []   # no price yet
FACTS = [
    "What it does: CleanTake listens to the clips you recorded, keeps your last take of every line, removes false starts, doubled words, phrases said again and clips that start over, and brings pauses to the pace you choose (Tight 0.2 s, Natural 0.35 s, Relaxed 0.6 s, or your own).",
    "Marking a redo: say a cue word on its own (\"again\", \"redo\" or one you set) or clap, and CleanTake cuts back to before it.",
    "Review: every cut and every possible repeat left in is listed under Removed, Small slips and Check these. Listen to it, put it back, use an earlier take instead, hear the join, or drag its edges on the waveform. On the Mac, keys do each of these.",
    "Script: paste the script and CleanTake matches it to the edit by sound, to show lines missing from the edit and to word the captions. It never cuts because of the script.",
    "Export: frame-accurate cuts with short fades, jump cuts hidden by alternating 100% and 110% framing, loudness to -14 LUFS, a lift at sentence ends, optional Apple voice isolation, and .srt captions. HEVC .mp4.",
    "Background: green screen keying or, without a screen, Apple's person cut-out; replace the background with a colour, an image, video clips placed in the edit, the blurred original or transparency.",
    "Social shapes: several exports at once for YouTube Video and Shorts, TikTok, Instagram Reel, Story and Post, Facebook Reel, Story and Feed, or a custom 480p to 4K size, cropped on the speaker's face, fitted with a blurred fill, or with bars. Stories come out as numbered parts of up to 60 seconds, split at pauses.",
    "Mac: a watched folder (for example AirDrop to Downloads) or the Photos library; clips recorded within 20 minutes become one edit, analysed on their own, with a notification when it's ready.",
    "Speech in English. Recognition runs on the device with Core ML; there's no account, no server and no analytics, and CleanTake contains no third-party code.",
    "Runs on Mac with macOS 15 or later and on iPhone and iPad with iOS 18 or later. " + STATUS,
    "Support: email, answered by a person.",
]
DOCS = {
    "support": ("CleanTake Support: Help and Questions", "Help with CleanTake: what it cuts, reviewing cuts, pace, captions, backgrounds and exports. A person answers by email."),
    "privacy": ("Privacy Policy · CleanTake", "CleanTake has no account, no server and no analytics: your recordings are processed and stored on your device."),
    "terms": ("Terms of Use · CleanTake", "CleanTake's terms: using the app, your recordings and edits, and Apple's standard license agreement."),
}
NOT_FOUND = ('<div class="doc"><h1>Page not found</h1><p>That page has moved or never existed.</p><p><a href="/cleantake-site/">Go to '
             'CleanTake\'s home page</a> or <a href="/cleantake-site/support.html">get support</a>.</p></div>')
LLMS_APP = f"""- [Home page]({BASE}): What CleanTake cuts, how review works, exports, backgrounds, questions
- [Support]({BASE}support.html): What it cuts, reviewing, pace, captions, backgrounds, exports
- [Privacy Policy]({BASE}privacy.html): No account, no server, no analytics; recordings stay on the device
- [Terms of Use]({BASE}terms.html): Using the app and your recordings; Apple's standard license agreement ({TERMS})"""

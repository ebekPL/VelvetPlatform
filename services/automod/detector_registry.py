from services.automod.detectors.spam import SpamDetector
from services.automod.detectors.invites import InviteDetector
from services.automod.detectors.links import LinkDetector
from services.automod.detectors.flood import FloodDetector
from services.automod.detectors.duplicate import DuplicateDetector
from services.automod.detectors.mentions import MentionDetector
from services.automod.detectors.caps import CapsDetector
from services.automod.detectors.emojis import EmojiDetector
from services.automod.detectors.attachments import AttachmentDetector


class DetectorRegistry:

    @staticmethod
    def get():

        return [

            SpamDetector(),

            InviteDetector(),

            LinkDetector(),

            FloodDetector(),

            DuplicateDetector(),

            MentionDetector(),

            CapsDetector(),

            EmojiDetector(),

            AttachmentDetector()

        ]

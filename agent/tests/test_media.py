# SPDX-License-Identifier: GPL-3.0-or-later

import tempfile
import unittest

from blagent.media import MediaLibrary


class NamedAttachmentTest(unittest.TestCase):
    def test_short_id_names_survive_image_registration_and_reload(self):
        with tempfile.TemporaryDirectory() as directory:
            library = MediaLibrary(directory)
            names = ['i1.png', 'i1.png', 'i2.preview.glb', 'i3', 'scene.blend']
            ids = [library.register_named_bytes(name.encode(), name) for name in names]
            self.assertEqual(len(set(ids)), len(names))
            self.assertEqual(ids[-1], 'scene.blend')
            image = library.register_bytes(b'render', 'image/png', 'Preview')
            restored = MediaLibrary(directory)
            self.assertEqual(restored.read_base64(image), 'cmVuZGVy')
            for media_id, name in zip(ids, names):
                with self.subTest(media_id=media_id):
                    item = restored.get(media_id)
                    self.assertIsNotNone(item)
                    with open(item.path, 'rb') as stream:
                        self.assertEqual(stream.read(), name.encode())

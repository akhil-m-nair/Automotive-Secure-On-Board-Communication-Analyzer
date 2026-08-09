#!/usr/bin/env python3

import xml.etree.ElementTree as ET


class ArxmlParser(object):

    NS = {
        'ar': 'http://autosar.org/schema/r4.0'
    }

    def __init__(self, filename):

        self.filename = filename

        self.datatypes = {}
        self.signals = {}
        self.pdus = {}
        self.frames = {}

        self.secured_pdus = {}

        self.frame_triggerings = {}
        self.frame_to_pdu = {}
        self.pdu_signals = {}

        self.e2e_profiles = []

# SecOC related info
        self.secoc_pdus = {}
        self.auth_profiles = {}
        self.freshness_profiles = {}
        self.secoc_database = {}

    def parse(self):

        tree = ET.parse(self.filename)
        root = tree.getroot()

        self._parse_datatypes(root)
        self._parse_signals(root)
        self._parse_pdus(root)
        self._parse_frames(root)
        self._parse_secured_pdus(root)

        self._parse_frame_triggerings(root)
        self._parse_pdu_mappings(root)
        self._parse_signal_mappings(root)
        self._parse_e2e_profiles(root)
        self._parse_secoc_config(root)
        self._parse_authentication_profiles(root)
        self._parse_freshness_profiles(root)
        self._build_secoc_database()


        return {
            'datatypes': self.datatypes,
            'signals': self.signals,
            'pdus': self.pdus,
            'frames': self.frames,
            'secured_pdus': self.secured_pdus,
            'secoc_pdus': self.secoc_pdus
        }

    def _text(self, node, xpath):

        elem = node.find(xpath, self.NS)

        if elem is None:
            return None

        return elem.text

    def _parse_datatypes(self, root):

        for dt in root.findall(
            './/ar:IMPLEMENTATION-DATA-TYPE',
            self.NS):

            name = self._text(
                dt,
                'ar:SHORT-NAME'
            )

            if not name:
                continue

            category = self._text(
                dt,
                'ar:CATEGORY'
            )

            self.datatypes[name] = {
                'category': category
            }

    def _parse_signals(self, root):

        for sig in root.findall(
            './/ar:SYSTEM-SIGNAL',
            self.NS):

            name = self._text(
                sig,
                'ar:SHORT-NAME'
            )

            if not name:
                continue

            desc = self._text(
                sig,
                'ar:DESC'
            )

            self.signals[name] = {
                'description': desc,
                'is_crc': 'CRC' in name,
                'is_counter': (
                    'SQC' in name or
                    'COUNTER' in name.upper()
                )
            }

    def _parse_pdus(self, root):

        pdu_tags = [
            'I-SIGNAL-I-PDU',
            'GENERAL-PURPOSE-PDU',
            'CONTAINER-I-PDU'
        ]

        for tag in pdu_tags:

            xpath = './/ar:' + tag

            for pdu in root.findall(
                xpath,
                self.NS):

                name = self._text(
                    pdu,
                    'ar:SHORT-NAME'
                )

                if not name:
                    continue

                length = self._text(
                    pdu,
                    'ar:LENGTH'
                )

                self.pdus[name] = {
                    'type': tag,
                    'length': length
                }

    def _parse_frames(self, root):

        for frame in root.findall(
            './/ar:CAN-FRAME',
            self.NS):

            name = self._text(
                frame,
                'ar:SHORT-NAME'
            )

            if not name:
                continue

            length = self._text(
                frame,
                'ar:FRAME-LENGTH'
            )

            self.frames[name] = {
                'length': length
            }

    def _parse_secured_pdus(self, root):

        for pdu in root.findall(
            './/ar:SECURED-I-PDU',
            self.NS):

            name = self._text(
                pdu,
                'ar:SHORT-NAME'
            )

            if not name:
                continue

            length = self._text(
                pdu,
                'ar:LENGTH'
            )

            self.secured_pdus[name] = {
                'length': length
            }

    def _parse_frame_triggerings(self, root):

        for trig in root.findall(
            './/ar:CAN-FRAME-TRIGGERING',
            self.NS):

            name = self._text(
                trig,
                'ar:SHORT-NAME'
            )

            can_id = self._text(
                trig,
                'ar:IDENTIFIER'
            )

            frame_ref = self._text(
                trig,
                'ar:FRAME-REF'
            )

            self.frame_triggerings[name] = {
                'can_id': can_id,
                'frame_ref': frame_ref
            }

    def _parse_pdu_mappings(self, root):

        for mapping in root.findall(
            './/ar:PDU-TO-FRAME-MAPPING',
            self.NS):

            pdu_ref = self._text(
                mapping,
                'ar:PDU-REF'
            )

            start_pos = self._text(
                mapping,
                'ar:START-POSITION'
            )

            self.frame_to_pdu[pdu_ref] = {
                'start_position': start_pos
            }

    def _parse_signal_mappings(self, root):

        for pdu in root.findall(
            './/ar:I-SIGNAL-I-PDU',
            self.NS):

            pdu_name = self._text(
                pdu,
                'ar:SHORT-NAME'
            )

            self.pdu_signals[pdu_name] = []

            mappings = pdu.findall(
                './/ar:I-SIGNAL-TO-PDU-MAPPING',
                self.NS
            )

            for mapping in mappings:

                signal_ref = self._text(
                    mapping,
                    'ar:I-SIGNAL-REF'
                )

                start_pos = self._text(
                    mapping,
                    'ar:START-POSITION'
                )

                self.pdu_signals[pdu_name].append({
                    'signal_ref': signal_ref,
                    'start_position': start_pos
                })

    def _parse_e2e_profiles(self, root):

        for elem in root.iter():

            tag = elem.tag.upper()

            if 'PROFILE_5' in tag:

                self.e2e_profiles.append({
                    'profile': '5'
                })

    def _parse_secoc_config(self, root):

        for pdu in root.findall(
            './/ar:SECURED-I-PDU',
            self.NS):

            self._parse_secoc_pdu_config(pdu)

    def _parse_secoc_pdu_config(self, pdu):

        name = self._text(
            pdu,
            'ar:SHORT-NAME'
        )

        length = self._text(
            pdu,
            'ar:LENGTH'
        )

        auth_profile = self._text(
            pdu,
            'ar:AUTHENTICATION-PROPS-REF'
        )

        freshness_profile = self._text(
            pdu,
            'ar:FRESHNESS-PROPS-REF'
        )

        payload_ref = self._text(
            pdu,
            'ar:PAYLOAD-REF'
        )

        auth_retries = self._text(
            pdu,
            'ar:SECURE-COMMUNICATION-PROPS/ar:AUTHENTICATION-RETRIES'
        )

        data_id = self._text(
            pdu,
            'ar:SECURE-COMMUNICATION-PROPS/ar:DATA-ID'
        )

        freshness_value_id = self._text(
            pdu,
            'ar:SECURE-COMMUNICATION-PROPS/ar:FRESHNESS-VALUE-ID'
        )

        key = None
        hash_value = None

        for sd in pdu.findall(
            './/ar:SD',
            self.NS):

            gid = sd.attrib.get('GID')

            if gid == 'PduSpecificKey':
                key = sd.text

            elif gid == 'PduSpecificHash':
                hash_value = sd.text

        self.secoc_pdus[name] = {
            'length': length,
            'auth_profile': auth_profile,
            'freshness_profile': freshness_profile,
            'payload_ref': payload_ref,
            'auth_retries': auth_retries,
            'data_id': data_id,
            'freshness_value_id': freshness_value_id,
            'key': key,
            'hash': hash_value
        }

    def _parse_authentication_profiles(self, root):

        for auth in root.findall(
        ".//ar:SECURE-COMMUNICATION-AUTHENTICATION-PROPS",
        self.NS):

          name = self._text(
              auth,
              "ar:SHORT-NAME"
          )

          if not name:
              continue

        algorithm = self._text(
            auth,
            "ar:AUTH-ALGORITHM"
        )

        auth_tx_length = self._text(
            auth,
            "ar:AUTH-INFO-TX-LENGTH"
        )

        self.auth_profiles[name] = {
            "algorithm": algorithm,
            "auth_tx_length": auth_tx_length
        }    

    def _parse_freshness_profiles(self, root):

        for profile in root.findall(
            ".//ar:SECURE-COMMUNICATION-FRESHNESS-PROPS",
            self.NS):

            name = self._text(
            profile,
            "ar:SHORT-NAME"
            )

            if not name:
                continue

            value_length = self._text(
            profile,
            "ar:FRESHNESS-VALUE-LENGTH"
            )

            tx_length = self._text(
            profile,
            "ar:FRESHNESS-VALUE-TX-LENGTH"
            )

            period_factor = self._text(
            profile,
            "ar:FRESHNESS-TIMESTAMP-TIME-PERIOD-FACTOR"
            )

            timestamp_enabled = self._text(
            profile,
            "ar:USE-FRESHNESS-TIMESTAMP"
        )

            self.freshness_profiles[name] = {
            "freshness_length": value_length,
            "freshness_tx_length": tx_length,
            "period_factor": period_factor,
            "timestamp_enabled": timestamp_enabled
        }

    def _build_secoc_database(self):

        for pdu_name, pdu_cfg in self.secoc_pdus.items():

            auth_profile_ref = pdu_cfg.get(
            "auth_profile"
            )

            freshness_profile_ref = pdu_cfg.get(
            "freshness_profile"
            )

            auth_profile_name = None

            freshness_profile_name = None

            if auth_profile_ref:
                auth_profile_name = (
                    auth_profile_ref.split("/")[-1]
            )

            if freshness_profile_ref:
                freshness_profile_name = (
                freshness_profile_ref.split("/")[-1]
            )

            auth_cfg = self.auth_profiles.get(
            auth_profile_name,
            {}
        )

            freshness_cfg = self.freshness_profiles.get(
            freshness_profile_name,
            {}
        )

            self.secoc_database[pdu_name] = {

                "data_id":
                    pdu_cfg.get("data_id"),

                "freshness_value_id":
                    pdu_cfg.get("freshness_value_id"),

                "algorithm":
                    auth_cfg.get("algorithm"),

                "auth_tx_length":
                    auth_cfg.get("auth_tx_length"),

                "freshness_length":
                    freshness_cfg.get(
                        "freshness_length"
                    ),

                "freshness_tx_length":
                   freshness_cfg.get(
                        "freshness_tx_length"
                    ),

                "timestamp_enabled":
                    freshness_cfg.get(
                        "timestamp_enabled"
                    ),

                "payload_ref":
                    pdu_cfg.get("payload_ref"),

                "key":
                    pdu_cfg.get("key"),

                "hash":
                    pdu_cfg.get("hash")
        }


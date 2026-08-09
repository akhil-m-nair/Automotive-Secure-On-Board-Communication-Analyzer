class ArxmlReporter(object):

    @staticmethod
    def print_summary(parser):

        print("")
        print("========== ARXML SUMMARY ==========")

        print("Datatypes     : %d" % len(parser.datatypes))
        print("Signals       : %d" % len(parser.signals))
        print("PDUs          : %d" % len(parser.pdus))
        print("Frames        : %d" % len(parser.frames))
        print("Secured PDUs  : %d" % len(parser.secured_pdus))
        print("SecOC PDUs    : %d" % len(parser.secoc_pdus))

        print("")
        ...
    
    @staticmethod
    def print_secoc_pdus(parser):

        print("")
        print("========== SECOC PDUS ==========")

        for pdu_name, cfg in parser.secoc_pdus.items():

            print("")
            print("PDU : %s" % pdu_name)
            print("--------------------------------")

            for key, value in cfg.items():

                print("%s : %s" % (key, value))

    @staticmethod
    def print_auth_profiles(parser):

        print("")
        print("========== AUTHENTICATION PROFILES ==========")

        for name, cfg in parser.auth_profiles.items():

            print("")
            print(name)

            for key, value in cfg.items():

                print("%s : %s" % (key, value))


    @staticmethod
    def print_freshness_profiles(parser):

        print("")
        print("========== FRESHNESS PROFILES ==========")

        for name, cfg in parser.freshness_profiles.items():

            print("")
            print(name)

            for key, value in cfg.items():

                print("%s : %s" % (key, value))

    @staticmethod
    def print_secoc_database(parser):

        print("")
        print("========== SECOC DATABASE ==========")

        for name, cfg in parser.secoc_database.items():

            print("")
            print(name)
            print("--------------------------------")

            for key, value in cfg.items():

                print("%s : %s" % (
                    key,
                    value
                ))

    @staticmethod
    def print_secoc_summary(parser):

        print("")
        print("========== SECOC SUMMARY ==========")
        print("")

        print("Total Secured PDUs : %d" %
          len(parser.secoc_pdus))

        print("")
        print("Authentication Profiles")
        print("-----------------------")

        for name, cfg in parser.auth_profiles.items():

            print(name)

            print(
                "    Algorithm       : %s" %
                cfg.get("algorithm")
            )

            print(
                "    Auth Length     : %s" %
                cfg.get("auth_tx_length")
            )

        print("")
        print("Freshness Profiles")
        print("------------------")

        for name, cfg in parser.freshness_profiles.items():

            print(name)

            print(
                "    Freshness Len   : %s" %
                cfg.get("freshness_length")
            )

            print(
                "    Tx Length       : %s" %
                cfg.get("freshness_tx_length")
            )

            print(
                "    Period Factor   : %s" %
                cfg.get("period_factor")
            )

            print(
                "    Timestamp       : %s" %
                cfg.get("timestamp_enabled")
            )

        print("")
        print("Secured PDUs")
        print("------------")

        for name, cfg in parser.secoc_database.items():

            print("")
            print(name)

            print(
                "    Data ID         : %s" %
                cfg.get("data_id")
            )

    

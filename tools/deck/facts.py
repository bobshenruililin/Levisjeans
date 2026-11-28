"""Numbers used on slides. Each one is in research/claim-ledger.csv."""
PRICE_LIST = 1199          # HK$, levi.com.hk listing for PC9 005013599, read 28 Nov 2026
PRICE_SALE = 199           # HK$, same page, "83% OFF", sold out
HK_MIN_WAGE = 43.1         # HK$/hour statutory minimum (verify date)
BD_ENTRY_WAGE = 12500      # Tk/month, garment grade 7 entry, from Dec 2023
HKD_BDT_DEC2023 = 14.08    # Tk per HK$, Dec 2023 (USD/BDT ~110 / USD/HKD ~7.81)

hours_hk = PRICE_LIST / HK_MIN_WAGE                       # 27.8 h
shifts_hk = hours_hk / 8                                   # 3.5 shifts
months_bd = PRICE_LIST * HKD_BDT_DEC2023 / BD_ENTRY_WAGE   # 1.35 months
cpw30 = PRICE_LIST / 30                                    # HK$40
cpw100 = PRICE_LIST / 100                                  # HK$12

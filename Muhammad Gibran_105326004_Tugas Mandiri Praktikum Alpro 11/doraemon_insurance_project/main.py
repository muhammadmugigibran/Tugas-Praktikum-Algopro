"""Program utama Doraemon Insurance."""

from doraemon_insurance import Claim, Policy


def main() -> None:
    # Instance Policy untuk Nobita dan Shizuka
    polis_nobita = Policy(nama="Nobita", usia=12, uang_pertanggungan=100_000_000)
    polis_shizuka = Policy(nama="Shizuka", usia=55, uang_pertanggungan=100_000_000)

    print("=== Daftar Polis & Premi ===")
    print(polis_nobita)
    print(polis_shizuka)

    # Instance Claim dan overloading operator '+'
    klaim_1 = Claim("Nobita", 2_500_000)
    klaim_2 = Claim("Shizuka", 4_000_000)
    klaim_3 = Claim("Nobita", 1_500_000)

    total_klaim = klaim_1 + klaim_2 + klaim_3

    print("\n=== Ringkasan Klaim ===")
    print(klaim_1)
    print(klaim_2)
    print(klaim_3)
    print(f"Total Klaim: Rp{total_klaim.nilai_klaim:,.0f}")


if __name__ == "__main__":
    main()
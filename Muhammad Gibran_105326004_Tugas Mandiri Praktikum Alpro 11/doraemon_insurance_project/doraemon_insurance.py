"""Modul Doraemon Insurance untuk pengelolaan polis dan klaim (Modul 11)."""


class Policy:
    """Cetakan polis asuransi peserta."""

    def __init__(self, nama: str, usia: int, uang_pertanggungan: float) -> None:
        self.nama = nama
        self.usia = usia
        self.uang_pertanggungan = uang_pertanggungan

    def hitung_premi(self) -> float:
        """Menghitung premi: 2% dari UP, naik 30% jika usia > 50 tahun."""
        premi = 0.02 * self.uang_pertanggungan
        if self.usia > 50:
            premi *= 1.30
        return premi

    def __str__(self) -> str:
        return (
            f"Polis {self.nama} (Usia: {self.usia}, "
            f"UP: Rp{self.uang_pertanggungan:,.0f}, "
            f"Premi: Rp{self.hitung_premi():,.0f})"
        )


class Claim:
    """Representasi klaim asuransi yang mendukung penjumlahan dengan '+'."""

    def __init__(self, pemegang_polis: str, nilai_klaim: float) -> None:
        self.pemegang_polis = pemegang_polis
        self.nilai_klaim = nilai_klaim

    def __add__(self, other: "Claim") -> "Claim":
        if not isinstance(other, Claim):
            return NotImplemented
        return Claim(
            pemegang_polis=f"{self.pemegang_polis} & {other.pemegang_polis}",
            nilai_klaim=self.nilai_klaim + other.nilai_klaim,
        )

    def __str__(self) -> str:
        return f"Klaim({self.pemegang_polis}): Rp{self.nilai_klaim:,.0f}"

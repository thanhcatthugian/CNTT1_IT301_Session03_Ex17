"""Sinh mã quà tặng cho chiến dịch khuyến mãi của ví MoMo."""


LIMIT = 100000


def clean_chars(chars):
    """List ký tự dùng để sinh mã: bỏ khoảng trắng, đổi sang chữ in hoa, mỗi ký tự một lần, xếp tăng dần."""
    specific = set()
    for i in chars:
        cleaned = i.strip().upper()
        if cleaned:
            specific.add(cleaned)
    return sorted(specific)


def count_codes(chars, length):
    """Số mã dài length ký tự lấy từ chars (đã làm sạch), hai ký tự đứng cạnh nhau không trùng nhau."""
    calc = len(clean_chars(chars))
    if length == 0 or calc == 0:
        return 0
    if calc == 1:
        return 1 if length == 1 else 0
    return calc*((calc-1)**(length-1))



def generate_codes(chars, length):
    """List mọi mã dài length ký tự theo quy tắc của count_codes, xếp tăng dần theo thứ tự từ điển."""
    cleaned = clean_chars(chars)
    if length <= 0 or not cleaned:
        return []
    result = []
    def pairing(current):
        if len(current)==length:
            result.append(current)
            return
        for i in cleaned:
            if not current or i!=current[-1]:
                pairing(current+i)
    pairing("")
    return result


def codes_message(chars, length):
    """Thông báo cho bộ phận khuyến mãi."""
    cleaned = clean_chars(chars)
    if length <= 0 or not cleaned: 
        return ("Cấu hình mã không hợp lệ.")
    total = count_codes(chars, length)
    if total == 0:
        return ("Không sinh được mã nào với cấu hình này.")
    if total > LIMIT:
        return (f"Có {total} mã, vượt giới hạn {LIMIT} mã mỗi lần sinh.")
    codes = generate_codes(chars, length)
    examples = ", ".join(codes[:3])
    return (f"Đã sinh {len(codes)} mã, ví dụ: {examples}")


if __name__ == "__main__":
    print(codes_message("AB12", 3))
    print(generate_codes("AB12", 2))
    print(codes_message(" b a 1 a ", 2))
    print(codes_message("7", 3))
    print(codes_message("0123456789", 12))
    print(codes_message("", 4))
    print("Số mã dài 8 từ chữ A-Z và số 0-9:", count_codes("ABCDEFGHIJKLMNOPQRSTUVWXYZ0123456789", 8))

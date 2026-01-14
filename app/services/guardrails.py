def check_special_cases(text: str):
    """
    Mengecek pertanyaan umum (identitas, sapaan) atau topik terlarang
    sebelum membuang resource GPU/CPU untuk generate.
    """
    text = text.lower()
    
    # 1. Cek Identitas
    if any(x in text for x in ["siapa kamu", "kamu siapa", "siapa anda", "bot apa", "aplikasi apa"]):
        return (
            "Halo! Saya adalah asisten cerdas dari aplikasi GeoValid. "
            "Saya dirancang khusus menggunakan kecerdasan buatan untuk membantu Anda memahami "
            "informasi seputar gempa bumi, sesar aktif, dan mitigasi bencana geologi di Indonesia."
        )
    
    # 2. Cek Kesopanan
    if any(x in text for x in ["terima kasih", "makasih", "thanks", "matur nuwun"]):
        return (
            "Sama-sama! Senang bisa membantu Anda memahami informasi geologi ini. "
            "Tetap waspada dan salam tangguh bencana! 🌍"
        )
        
    # 3. Filter Topik Terlarang
    forbidden_words = ["resep", "masak", "politik", "presiden", "sepak bola", "pacar", "lagu"]
    if any(word in text for word in forbidden_words):
         return (
            "Mohon maaf, saya tidak dapat menjawab pertanyaan tersebut. "
            "Sebagai asisten GeoValid, kapabilitas saya dikhususkan untuk analisis geologi, kegempaan, dan sesar aktif."
        )

    return None
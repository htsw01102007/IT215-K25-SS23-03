# CSDL Tài khoản giả lập trong RAM
USERS = {
    "admin01": {
        "username": "admin01",
        "password": "123456",
        "role": "admin",
        "is_active": True,
    },
    "student01": {
        "username": "student01",
        "password": "123456",
        "role": "user",
        "is_active": True,
    },
    "student02": {
        "username": "student02",
        "password": "123456",
        "role": "user",
        "is_active": False, 
    },
}


RESOURCES = [
    {
        "id": 1,
        "title": "JWT Authorization Guide",
        "description": "Tài liệu hướng dẫn giải mã và bảo mật JWT",
        "url": "https://example.com/jwt.pdf",
        "is_published": True,
        "created_by": "admin01",
    },
    {
        "id": 2,
        "title": "Internal Exam Cheatsheet",
        "description": "Đề thi và đáp án nội bộ chưa công khai",
        "url": "https://example.com/exam.pdf",
        "is_published": False,
        "created_by": "admin01",
    },
]
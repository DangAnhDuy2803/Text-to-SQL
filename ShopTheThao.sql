-- 1. Tạo Database
CREATE DATABASE ShopTheThao;
GO
USE ShopTheThao;
GO

-- 2. Tạo bảng Khách Hàng
CREATE TABLE KhachHang (
    MaKH INT PRIMARY KEY IDENTITY(1,1),
    TenKH NVARCHAR(100),
    SoDienThoai VARCHAR(15),
    NgayDangKy DATE
);

-- 3. Tạo bảng Sản Phẩm
CREATE TABLE SanPham (
    MaSP INT PRIMARY KEY IDENTITY(1,1),
    TenSP NVARCHAR(100),
    DanhMuc NVARCHAR(50),
    Gia DECIMAL(18,2)
);

-- 4. Tạo bảng Đơn Hàng
CREATE TABLE DonHang (
    MaDon INT PRIMARY KEY IDENTITY(1,1),
    MaKH INT FOREIGN KEY REFERENCES KhachHang(MaKH),
    MaSP INT FOREIGN KEY REFERENCES SanPham(MaSP),
    SoLuong INT,
    NgayMua DATE,
    TongTien DECIMAL(18,2)
);

-- 5. Thêm dữ liệu mẫu (Mock Data)
INSERT INTO KhachHang (TenKH, SoDienThoai, NgayDangKy) VALUES 
(N'Dương Đức Vật Tay', '0901234567', '2025-10-01'),
(N'Lê Quang Liêm', '0987654321', '2025-11-15'),
(N'Nguyễn Xuân Son', '0912345678', '2026-01-10'),
(N'Độ Năm Trăm', '0933445566', '2026-02-01'),
(N'Đặng Văn Lâm', '0944556677', '2026-02-15'),
(N'Trần Đức Minh', '0955667788', '2026-03-01');

INSERT INTO SanPham (TenSP, DanhMuc, Gia) VALUES 
(N'Nike Air Force', N'Giày thể thao', 2500000),
(N'Áo MU', N'Áo thể thao', 1200000),
(N'Adidas F50 Pro', N'Giày thể thao', 4500000),
(N'Vợt cầu lông Yonex', N'Phụ kiện thể thao', 3200000),
(N'Bóng Al Rihla', N'Dụng cụ', 1800000),
(N'Tạ tay 5kg', N'Dụng cụ tập', 500000),
(N'Găng tay thủ môn Adidas', N'Phụ kiện thể thao', 1500000);

INSERT INTO DonHang (MaKH, MaSP, SoLuong, NgayMua, TongTien) VALUES 
(1, 1, 2, '2025-11-20', 5000000),
(2, 2, 1, '2025-11-25', 1200000),
(1, 3, 3, '2026-03-10', 13500000),
(4, 4, 1, '2026-03-05', 3200000),
(5, 7, 2, '2026-03-12', 3000000),
(6, 4, 2, '2026-03-15', 6400000),
(3, 5, 5, '2026-03-20', 9000000);
GO

SELECT * FROM DonHang
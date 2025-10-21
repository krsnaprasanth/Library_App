CREATE DATABASE library_db;

USE library_db;

CREATE TABLE Books (
	book_id INT AUTO_INCREMENT PRIMARY KEY,
	title VARCHAR(255) NOT NULL,
	author VARCHAR(255) NOT NULL,
	genre VARCHAR(100),
	publication_year INT,
	status VARCHAR(50) DEFAULT 'Available'
);

INSERT INTO Books (book_id, title, author, genre, publication_year) VALUES
(101, 'The Great Gatsby', 'F. Scott Fitzgerald', 'Classic', 1925),
(102, 'To Kill a Mockingbird', 'Harper Lee', 'Classic', 1960),
(103, '1984', 'George Orwell', 'Dystopian', 1949),
(104, 'Pride and Prejudice', 'Jane Austen', 'Romance', 1813),
(105, 'The Catcher in the Rye', 'J.D. Salinger', 'Coming-of-Age', 1951),
(106, 'The Hobbit', 'J.R.R. Tolkien', 'Fantasy', 1937),
(107, 'Lord of the Rings', 'J.R.R. Tolkien', 'Fantasy', 1954),
(108, 'Dune', 'Frank Herbert', 'Science Fiction', 1965),
(109, 'Foundation', 'Isaac Asimov', 'Science Fiction', 1951),
(110, 'Brave New World', 'Aldous Huxley', 'Dystopian', 1932),
(111, 'Moby Dick', 'Herman Melville', 'Adventure', 1851),
(112, 'War and Peace', 'Leo Tolstoy', 'Historical Fiction', 1869),
(113, 'The Odyssey', 'Homer', 'Epic Poetry', -800),
(114, 'Crime and Punishment', 'Fyodor Dostoevsky', 'Philosophical Fiction', 1866),
(115, 'Don Quixote', 'Miguel de Cervantes', 'Satire', 1605),
(116, 'One Hundred Years of Solitude', 'Gabriel Garcia Marquez', 'Magical Realism', 1967),
(117, 'The Alchemist', 'Paulo Coelho', 'Philosophical Fiction', 1988),
(118, 'The Hitchhiker''s Guide to the Galaxy', 'Douglas Adams', 'Science Fiction', 1979),
(119, 'Harry Potter and the Sorcerer''s Stone', 'J.K. Rowling', 'Fantasy', 1997),
(120, 'The Hunger Games', 'Suzanne Collins', 'Young Adult Dystopian', 2008),
(121, 'Gone Girl', 'Gillian Flynn', 'Thriller', 2012),
(122, 'The Girl with the Dragon Tattoo', 'Stieg Larsson', 'Mystery', 2005),
(123, 'Educated', 'Tara Westover', 'Memoir', 2018),
(124, 'Becoming', 'Michelle Obama', 'Memoir', 2018),
(125, 'Where the Crawdads Sing', 'Delia Owens', 'Literary Fiction', 2018);


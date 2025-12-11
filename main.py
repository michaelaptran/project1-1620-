from television import *


def main() -> None:
    """
    App point of entry
    """
    application = QApplication([])
    window = Television()
    window.show()
    application.exec()


if __name__ == '__main__':
    main()

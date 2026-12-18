from aiogram import Router
from aiogram.filters import Command
from aiogram.fsm.context import FSMContext
from aiogram.fsm.state import State, StatesGroup
from aiogram.types import Message

router = Router()


# 1. Класс состояний (3 шага)
class MovieForm(StatesGroup):
    title = State()
    genre = State()
    rating = State()


# 2. Запуск анкеты по команде /form
@router.message(Command("form"))
async def start_form(message: Message, state: FSMContext):
    await state.set_state(MovieForm.title)
    await message.answer("Введите название фильма:")


# Шаг 1: получаем название
@router.message(MovieForm.title)
async def process_title(message: Message, state: FSMContext):
    await state.update_data(title=message.text)
    await state.set_state(MovieForm.genre)
    await message.answer("Введите жанр фильма:")


# Шаг 2: получаем жанр
@router.message(MovieForm.genre)
async def process_genre(message: Message, state: FSMContext):
    await state.update_data(genre=message.text)
    await state.set_state(MovieForm.rating)
    await message.answer("Поставьте оценку фильму от 1 до 10:")


# Шаг 3: проверяем число, выводим итог и очищаем состояние
@router.message(MovieForm.rating)
async def process_rating(message: Message, state: FSMContext):
    # Проверка ввода на число
    if not message.text.isdigit():
        await message.answer("Ошибка! Оценка должна быть числом. Введите число:")
        return

    rating = int(message.text)
    if not (1 <= rating <= 10):
        await message.answer("Введите число от 1 до 10:")
        return

    await state.update_data(rating=rating)
    data = await state.get_data()

    await message.answer(
        f"✅ Фильм добавлен!\n\n"
        f"Название: {data['title']}\n"
        f"Жанр: {data['genre']}\n"
        f"Оценка: {data['rating']}/10"
    )

    # Очищаем состояние
    await state.clear()
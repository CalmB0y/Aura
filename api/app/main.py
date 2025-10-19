from fastapi import FastAPI
from routers import user, profile, photo, interaction, vector

app = FastAPI(title="Aura")

# Подключаем роутеры
app.include_router(user.router)
app.include_router(profile.router)
app.include_router(photo.router)
app.include_router(interaction.router)
app.include_router(vector.router)

# Простейший healthcheck
@app.get("/health")
async def healthcheck():
    return {"status": "ok"}


export default {
  async fetch(request, env) {
    return new Response(
      JSON.stringify({
        status: "online",
        bot: "Pocket Signal Pro",
        message: "Bot avviato correttamente"
      }),
      {
        headers: {
          "Content-Type": "application/json"
        }
      }
    );
  }
};


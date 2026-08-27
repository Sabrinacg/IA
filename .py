import customtkinter as ctk


ctk.set_appearance_mode("dark")
ctk.set_default_color_theme("blue")

class ChatBotApp(ctk.CTk):
    def __init__(self):
        super().__init__()

        self.title(" Boot Calculadora")
        self.geometry("400x500")


        self.grid_rowconfigure(0, weight=1)
        self.grid_columnconfigure(0, weight=1)

        self.chat_display = ctk.CTkTextbox(self, width=380, height=400)
        self.chat_display.grid(row=0, column=0, padx=10, pady=10, sticky="nsew")
        self.chat_display.configure(state="disabled")

        self.input_field = ctk.CTkEntry(self, placeholder_text="Digite uma conta ", width=300)
        self.input_field.grid(row=1, column=0, padx=(10, 100), pady=10, sticky="ew")
        self.input_field.bind("<Return>", lambda e: self.send_message())

        self.send_button = ctk.CTkButton(self, text="Enviar", width=80, command=self.send_message)
        self.send_button.grid(row=1, column=0, padx=(310, 10), pady=10)

        self.append_message("Boot: Olá! Digite uma conta para eu resolver!")

    def append_message(self, text):
        self.chat_display.configure(state="normal")
        self.chat_display.insert("end", text + "\n")
        self.chat_display.configure(state="disabled")
        self.chat_display.see("end")

    def get_bot_response(self, user_text):
        texto_limpo = user_text.lower().strip()
        
        # Comandos básicos do chat
        if "oi" in texto_limpo or "ola" in texto_limpo:
            return "Boot: Olá! Tudo bem? Envie-me uma conta matemática!"
        elif "sair" in texto_limpo:
            self.destroy()
            return ""

      
        try:
          
            expressao = texto_limpo.replace("x", "*")
            
     
            resultado = eval(expressao)
            return f"Boot: O resultado de {user_text} é = {resultado}"
        except ZeroDivisionError:
            return "Boot: Erro! Não é possível dividir por zero."
        except Exception:
            return "Bo0t: Não entendi. Digite uma conta válida."

    def send_message(self):
        user_text = self.input_field.get()
        if user_text:
            self.append_message(f"Você: {user_text}")
            self.input_field.delete(0, 'end')
         
            response = self.get_bot_response(user_text)
            if response:
                self.after(500, lambda: self.append_message(response))

if __name__ == "__main__":
    app = ChatBotApp()
    app.mainloop()

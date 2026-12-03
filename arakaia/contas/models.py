from django.contrib.auth.models import AbstractBaseUser, BaseUserManager
from django.db import models


class ContaManager(BaseUserManager):
    """Cria contas comuns e de administrador (usado pelo createsuperuser)."""
    def create_user(self, nome, sobrenome, nome_usuario, email, password=None):
        """Cria uma conta comum com e-mail e senha obrigatórios."""
        # e-mail e nome de usuário são obrigatórios
        if not email:
            raise ValueError('O usuário precisa ter um e-mail')
        if not nome_usuario:
            raise ValueError('O usuário precisa ter um nome de usuário')

        # monta a conta com o e-mail normalizado
        conta = self.model(
            email=self.normalize_email(email),
            nome_usuario=nome_usuario,
            nome=nome,
            sobrenome=sobrenome,
        )
        conta.set_password(password)  # guarda a senha com hash
        conta.save(using=self._db)
        return conta

    def create_superuser(self, nome, sobrenome, nome_usuario, email, password):
        """Cria uma conta com todas as permissões do admin."""
        # cria a conta comum e depois dá todas as permissões
        conta = self.create_user(
            email=self.normalize_email(email),
            nome_usuario=nome_usuario,
            password=password,
            nome=nome,
            sobrenome=sobrenome,
        )
        conta.is_admin = True
        conta.is_staff = True
        conta.is_active = True
        conta.is_superadmin = True
        conta.save(using=self._db)
        return conta


class Conta(AbstractBaseUser):
    """Usuário do site: o login é feito pelo e-mail. 'organizador' libera a área de eventos."""
    # dados pessoais
    nome = models.CharField(max_length=50)
    sobrenome = models.CharField(max_length=50)
    nome_usuario = models.CharField(max_length=50, unique=True)
    email = models.EmailField(max_length=100, unique=True)
    telefone = models.CharField(max_length=50)
    organizador = models.BooleanField(default=False)  # True = pode criar eventos e vender ingressos

    # datas e permissões usadas pelo Django e pelo admin
    data_criacao = models.DateTimeField(auto_now_add=True)
    ultimo_login = models.DateTimeField(null=True, blank=True)
    is_admin = models.BooleanField(default=False)
    is_staff = models.BooleanField(default=False)
    is_active = models.BooleanField(default=True)
    is_superadmin = models.BooleanField(default=False)

    # campo usado no login
    USERNAME_FIELD = 'email'
    REQUIRED_FIELDS = ['nome_usuario', 'nome', 'sobrenome']

    # gerenciador usado em Conta.objects.create_user(...)
    objects = ContaManager()

    # nomes mostrados no admin
    class Meta:
        verbose_name = 'conta'
        verbose_name_plural = 'contas'

    # texto que representa a conta no admin
    def __str__(self):
        return self.email

    # permissões do admin do Django
    def has_perm(self, perm, obj=None):
        return self.is_admin

    def has_module_perms(self, app_label):
        return True

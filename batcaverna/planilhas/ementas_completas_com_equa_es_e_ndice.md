# 📚 Ementas das Disciplinas — Engenharia Elétrica

## 📑 Índice

* [1. Circuitos Elétricos CC](#1-circuitos-elétricos-cc)

  * [1.1. Leis Básicas, Associação de Resistores e Amp-Ops](#11-leis-básicas-associação-de-resistores-e-amp-ops)

  * [1.2. Métodos de Análise e Teoremas de Circuitos](#12-métodos-de-análise-e-teoremas-de-circuitos)

  * [1.3. Circuitos Elétricos de 1ª e 2ª Ordem](#13-circuitos-elétricos-de-1ª-e-2ª-ordem)

* [2. Circuitos Digitais](#2-circuitos-digitais)

  * [2.1. Códigos e Sistemas Numéricos](#21-códigos-e-sistemas-numéricos)

  * [2.2. Circuitos Lógicos Combinacionais e Portas](#22-circuitos-lógicos-combinacionais-e-portas)

  * [2.3. Circuitos Sequenciais, Latches e Flip-Flops](#23-circuitos-sequenciais-latches-e-flip-flops)

* [3. Cálculo 4](#3-cálculo-4)

  * [3.1. Séries Infinitas](#31-séries-infinitas)

  * [3.2. Transformada de Laplace](#32-transformada-de-laplace)

  * [3.3. Sistemas de Equações Diferenciais](#33-sistemas-de-equações-diferenciais)

  * [3.4. Séries de Fourier](#34-séries-de-fourier)

  * [3.5. Equações Diferenciais Parciais Clássicas](#35-equações-diferenciais-parciais-clássicas)

* [4. Sinais e Sistemas](#4-sinais-e-sistemas)

  * [4.1. Sinais e suas Classificações](#41-sinais-e-suas-classificações)

  * [4.2. Sistemas e suas Classificações](#42-sistemas-e-suas-classificações)

  * [4.3. Respostas de Sistemas em Tempo Contínuo](#43-respostas-de-sistemas-em-tempo-contínuo)

  * [4.4. Respostas de Sistemas em Tempo Discreto](#44-respostas-de-sistemas-em-tempo-discreto)

  * [4.5. Funções de Transferência em Tempo Contínuo](#45-funções-de-transferência-em-tempo-contínuo)

  * [4.6. Transformada Z](#46-transformada-z)

  * [4.7. Funções de Transferência em Tempo Discreto](#47-funções-de-transferência-em-tempo-discreto)

  * [4.8. Análise de Fourier em Tempo Discreto](#48-análise-de-fourier-em-tempo-discreto)

  * [4.9. Espaço de Estados](#49-espaço-de-estados)

* [5. Cálculo 3](#5-cálculo-3)

  * [5.1. Integrais Múltiplas](#51-integrais-múltiplas)

  * [5.2. Campos Vetoriais e Operadores Diferenciais](#52-campos-vetoriais-e-operadores-diferenciais)

  * [5.3. Curvas no \$\\mathbb{R}^2$ e no $\\mathbb{R}^3$](#53-curvas-no-mathbbr2-e-no-mathbbr3)

  * [5.4. Integrais de Linha](#54-integrais-de-linha)

  * [5.5. Superfície](#55-superfície)

  * [5.6. Integrais de Superfície](#56-integrais-de-superfície)

* [6. Eletromagnetismo](#6-eletromagnetismo)

  * [6.1. Análise Vetorial](#61-análise-vetorial)

  * [6.2. Campo Elétrico Estacionário](#62-campo-elétrico-estacionário)

  * [6.3. Energia e Potencial Elétrico](#63-energia-e-potencial-elétrico)

  * [6.4. Campo Elétrico em Meio Material](#64-campo-elétrico-em-meio-material)

  * [6.5. Dielétricos e Capacitância](#65-dielétricos-e-capacitância)

  * [6.6. Equações de Poisson e Laplace](#66-equações-de-poisson-e-laplace)

  * [6.7. Campo Magnético Estacionário](#67-campo-magnético-estacionário)

  * [6.8. Força, Materiais, Dispositivos Magnéticos e Indutância](#68-força-materiais-dispositivos-magnéticos-e-indutância)

  * [6.9. Campos Variantes no Tempo e Equações de Maxwell](#69-campos-variantes-no-tempo-e-equações-de-maxwell)

## 1. Circuitos Elétricos CC

### 1.1. Leis Básicas, Associação de Resistores e Amp-Ops

* **1.1.1. Conceitos Básicos de Eletricidade (Corrente e Tensão):**
  

  $$
  i(t) = \frac{dq(t)}{dt}, \qquad v_{ab} = \frac{dw}{dq}
  $$

* **1.1.2. Potência e Energia:**
  

  $$
  p(t) = v(t) \cdot i(t), \qquad w(t) = \int_{t_0}^{t} p(\tau)\,d\tau
  $$

* **1.1.3. Lei de Ohm:**
  

  $$
  v(t) = R \cdot i(t), \qquad G = \frac{1}{R}
  $$

* **1.1.4. Leis de Kirchhoff (LKC e LKT):**
  

  $$
  \sum_{n=1}^{N} i_n = 0 \quad (\text{LKC}), \qquad \sum_{m=1}^{M} v_m = 0 \quad (\text{LKT})
  $$

* **1.1.5. Associação de Resistores (Série, Paralelo,** $\Delta \leftrightarrow \text{Y}$**):**
  

  $$
  R_{\text{eq, série}} = \sum_{k=1}^{N} R_k, \qquad \frac{1}{R_{\text{eq, par}}} = \sum_{k=1}^{N} \frac{1}{R_k}
  $$

  $$
  R_1 = \frac{R_b R_c}{R_a + R_b + R_c}, \qquad R_a = \frac{R_1 R_2 + R_2 R_3 + R_3 R_1}{R_1}
  $$

* **1.1.6. Divisor de Tensão e de Corrente:**
  

  $$
  v_k = \frac{R_k}{R_{\text{eq}}} v_{\text{total}}, \qquad i_k = \frac{G_k}{G_{\text{eq}}} i_{\text{total}} = \frac{R_{\text{eq}}}{R_k} i_{\text{total}}
  $$

* **1.1.7. Amplificador Operacional Ideal (Ganho Inversor e Não-Inversor):**
  

  $$
  v_+ = v_-, \qquad i_+ = i_- = 0
  $$

  $$
  v_o = -\frac{R_f}{R_1} v_i \quad (\text{Inversor}), \qquad v_o = \left(1 + \frac{R_f}{R_1}\right) v_i \quad (\text{Não-Inversor})
  $$

### 1.2. Métodos de Análise e Teoremas de Circuitos

* **1.2.1. Análise Nodal e Análise de Malhas:**
  

  $$
  \mathbf{G}\mathbf{v} = \mathbf{i} \quad (\text{Nodal}), \qquad \mathbf{R}\mathbf{i} = \mathbf{v} \quad (\text{Malhas})
  $$

* **1.2.2. Linearidade e Superposição:**
  

  $$
  y\left(\sum_{k} a_k x_k\right) = \sum_{k} a_k y(x_k)
  $$

* **1.2.3. Transformação de Fontes:**
  

  $$
  V_s = I_s \cdot R_s \iff I_s = \frac{V_s}{R_s}
  $$

* **1.2.4. Teorema de Thévenin e Teorema de Norton:**
  

  $$
  V_{\text{Th}} = v_{\text{ca}}, \qquad I_{\text{N}} = i_{\text{cc}}, \qquad R_{\text{Th}} = R_{\text{N}} = \frac{V_{\text{Th}}}{I_{\text{N}}}
  $$

* **1.2.5. Máxima Transferência de Potência:**
  

  $$
  R_L = R_{\text{Th}} \implies P_{\text{máx}} = \frac{V_{\text{Th}}^2}{4 R_{\text{Th}}}
  $$

### 1.3. Circuitos Elétricos de 1ª e 2ª Ordem

* **1.3.1. Capacitores:**
  

  $$
  i_C(t) = C \frac{dv_C(t)}{dt}, \qquad v_C(t) = \frac{1}{C} \int_{t_0}^{t} i_C(\tau)\,d\tau + v_C(t_0), \qquad w_C(t) = \frac{1}{2} C v_C^2(t)
  $$

* **1.3.2. Indutores:**
  

  $$
  v_L(t) = L \frac{di_L(t)}{dt}, \qquad i_L(t) = \frac{1}{L} \int_{t_0}^{t} v_L(\tau)\,d\tau + i_L(t_0), \qquad w_L(t) = \frac{1}{2} L i_L^2(t)
  $$

* **1.3.3. Circuitos de 1ª Ordem (**$RC$ **e** $RL$**):**
  

  $$
  x(t) = x(\infty) + \left[x(0) - x(\infty)\right] e^{-t/\tau}, \qquad \tau_{RC} = R_{\text{Th}} C, \qquad \tau_{RL} = \frac{L}{R_{\text{Th}}}
  $$

* **1.3.4. Circuitos de 2ª Ordem (**$RLC$ **Série e Paralelo):**
  

  $$
  \frac{d^2 x(t)}{dt^2} + 2\alpha \frac{dx(t)}{dt} + \omega_0^2 x(t) = f(t)
  $$

  $$
  \omega_0 = \frac{1}{\sqrt{LC}}, \qquad \alpha_{\text{série}} = \frac{R}{2L}, \qquad \alpha_{\text{paralelo}} = \frac{1}{2RC}
  $$

* **1.3.5. Impedâncias no Domínio de Laplace:**
  

  $$
  Z_R(s) = R, \qquad Z_L(s) = sL, \qquad Z_C(s) = \frac{1}{sC}
  $$

## 2. Circuitos Digitais

### 2.1. Códigos e Sistemas Numéricos

* **2.1.1. Código de Hamming (Bits de Paridade** $r$ **para** $m$ **bits de dados):**
  

  $$
  2^r \ge m + r + 1
  $$

* **2.1.2. Conversão Binário para Código Gray (**$B \to G$**):**
  

  $$
  G_{n-1} = B_{n-1}, \qquad G_i = B_{i+1} \oplus B_i \quad (0 \le i \le n-2)
  $$

* **2.1.3. Código BCD (8421):**
  

  $$
  N_{10} = \sum_{k=0}^{d-1} D_k \cdot 10^k, \qquad D_k = (b_3 b_2 b_1 b_0)_2 \in [0, 9]
  $$

### 2.2. Circuitos Lógicos Combinacionais e Portas

* **2.2.1. Álgebra Booleana e Teoremas de De Morgan:**
  

  $$
  \overline{A \cdot B} = \overline{A} + \overline{B}, \qquad \overline{A + B} = \overline{A} \cdot \overline{B}
  $$

* **2.2.2. Portas Lógicas Básicas e Universais (**$\text{NAND}$ **/** $\text{NOR}$**):**
  

  $$
  Y_{\text{AND}} = A \cdot B, \qquad Y_{\text{OR}} = A + B, \qquad Y_{\text{NOT}} = \overline{A}, \qquad Y_{\text{XOR}} = A \oplus B = A\overline{B} + \overline{A}B
  $$

  $$
  Y_{\text{NAND}} = \overline{A \cdot B}, \qquad Y_{\text{NOR}} = \overline{A + B}
  $$

* **2.2.3. Formas Canônicas (Soma de Produtos e Produto de Somas):**
  

  $$
  F = \sum m(i) \quad (\text{SOP}), \qquad F = \prod M(j) \quad (\text{POS})
  $$

### 2.3. Circuitos Sequenciais, Latches e Flip-Flops

* **2.3.1. Latch SR (com portas** $\text{NAND}$ **ativas em nível baixo):**
  

  $$
  Q_{n+1} = \overline{\overline{S} \cdot \overline{Q}_n}, \qquad \overline{Q}_{n+1} = \overline{\overline{R} \cdot Q_n}
  $$

* **2.3.2. Equações Características dos Flip-Flops (**$\text{SR}$**,** $\text{JK}$**,** $\text{D}$**,** $\text{T}$**):**
  

  $$
  Q(t+1) = S + \overline{R}Q(t) \quad (\text{FF SR, com } SR = 0)
  $$

  $$
  Q(t+1) = J\overline{Q}(t) + \overline{K}Q(t) \quad (\text{FF JK})
  $$

  $$
  Q(t+1) = D \quad (\text{FF D})
  $$

  $$
  Q(t+1) = T \oplus Q(t) = T\overline{Q}(t) + \overline{T}Q(t) \quad (\text{FF T})
  $$

* **2.3.3. Contadores e Registradores (Módulo** $M$ **para** $n$ **Flip-Flops):**
  

  $$
  M_{\text{máx}} = 2^n, \qquad f_{\text{saída}} = \frac{f_{\text{clock}}}{2^n}
  $$

## 3. Cálculo 4

### 3.1. Séries Infinitas

* **3.1.1. Sequências e Séries Numéricas:**
  

  $$
  S = \sum_{n=1}^{\infty} a_n = \lim_{N \to \infty} \sum_{n=1}^{N} a_n
  $$

* **3.1.2. Condição Necessária de Convergência (Teste do Termo Geral):**
  

  $$
  \sum_{n=1}^{\infty} a_n \text{ converge} \implies \lim_{n \to \infty} a_n = 0
  $$

* **3.1.3. Critérios de Convergência (Razão e Raiz):**
  

  $$
  L = \lim_{n \to \infty} \left\vert{}\frac{a_{n+1}}{a_n}\right\vert{} \quad (\text{Razão}), \qquad L = \lim_{n \to \infty} \sqrt[n]{\vert{}a_n\vert{}} \quad (\text{Raiz}) \implies \begin{cases} L < 1 & \text{converge} \\ L > 1 & \text{diverge} \end{cases}
  $$

* **3.1.4. Séries de Potências, Raio de Convergência e Taylor:**
  

  $$
  f(x) = \sum_{n=0}^{\infty} c_n (x - x_0)^n = \sum_{n=0}^{\infty} \frac{f^{(n)}(x_0)}{n!} (x - x_0)^n, \qquad R = \frac{1}{\limsup_{n \to \infty} \sqrt[n]{\vert{}c_n\vert{}}}
  $$

* **3.1.5. Diferenciação e Integração Termo a Termo:**
  

  $$
  f'(x) = \sum_{n=1}^{\infty} n c_n (x - x_0)^{n-1}, \qquad \int f(x)\,dx = C + \sum_{n=0}^{\infty} \frac{c_n}{n+1} (x - x_0)^{n+1}
  $$

* **3.1.6. Resolução de EDO Linear por Séries de Potências (Ponto Ordinário):**
  

  $$
  y'' + P(x)y' + Q(x)y = 0 \implies y(x) = \sum_{n=0}^{\infty} c_n (x - x_0)^n
  $$

### 3.2. Transformada de Laplace

* **3.2.1. Definição e Transformada Inversa (Integral de Bromwich):**
  

  $$
  F(s) = \mathcal{L}\{f(t)\} = \int_{0}^{\infty} f(t) e^{-st}\,dt, \qquad f(t) = \mathcal{L}^{-1}\{F(s)\} = \frac{1}{2\pi j} \int_{\gamma - j\infty}^{\gamma + j\infty} F(s) e^{st}\,ds
  $$

* **3.2.2. Propriedade da Derivada (Solução de EDOs):**
  

  $$
  \mathcal{L}\{f^{(n)}(t)\} = s^n F(s) - \sum_{k=0}^{n-1} s^{n-1-k} f^{(k)}(0)
  $$

* **3.2.3. Função Degrau Unitário** $u_c(t)$ **e Translação:**
  

  $$
  \mathcal{L}\{u_c(t)\} = \frac{e^{-cs}}{s}, \qquad \mathcal{L}\{u_c(t) f(t - c)\} = e^{-cs} F(s)
  $$

* **3.2.4. Função Delta de Dirac** $\delta(t - c)$ **e sua Transformada:**
  

  $$
  \int_{-\infty}^{\infty} f(t)\delta(t - c)\,dt = f(c), \qquad \mathcal{L}\{\delta(t - c)\} = e^{-cs}
  $$

* **3.2.5. Teorema da Convolução:**
  

  $$
  (f * g)(t) = \int_{0}^{t} f(\tau)g(t - \tau)\,d\tau \iff \mathcal{L}\{(f * g)(t)\} = F(s) \cdot G(s)
  $$

### 3.3. Sistemas de Equações Diferenciais

* **3.3.1. Redução de EDO de Ordem** $n$ **para Sistema de 1ª Ordem:**
  

  $$
  y^{(n)} = F(t, y, y', \dots, y^{(n-1)}) \implies \mathbf{x}'(t) = \mathbf{A}(t)\mathbf{x}(t) + \mathbf{g}(t)
  $$

* **3.3.2. Método Matricial (Autovalores e Autovetores):**
  

  $$
  \det(\mathbf{A} - \lambda \mathbf{I}) = 0, \qquad (\mathbf{A} - \lambda \mathbf{I})\mathbf{v} = \mathbf{0} \implies \mathbf{x}_h(t) = \sum_{k=1}^{n} c_k \mathbf{v}_k e^{\lambda_k t}
  $$

* **3.3.3. Sistemas Não-Homogêneos (Variação de Parâmetros / Matriz Fundamental** $\mathbf{\Psi}(t)$**):**
  

  $$
  \mathbf{x}(t) = \mathbf{\Psi}(t)\mathbf{c} + \mathbf{\Psi}(t) \int \mathbf{\Psi}^{-1}(t)\mathbf{g}(t)\,dt
  $$

### 3.4. Séries de Fourier

* **3.4.1. Definição Trigonométrica (Período** $T = 2L$**):**
  

  $$
  f(x) \sim \frac{a_0}{2} + \sum_{n=1}^{\infty} \left[ a_n \cos\left(\frac{n\pi x}{L}\right) + b_n \sin\left(\frac{n\pi x}{L}\right) \right]
  $$

  $$
  a_n = \frac{1}{L} \int_{-L}^{L} f(x)\cos\left(\frac{n\pi x}{L}\right)\,dx, \qquad b_n = \frac{1}{L} \int_{-L}^{L} f(x)\sin\left(\frac{n\pi x}{L}\right)\,dx
  $$

* **3.4.2. Teorema de Convergência de Fourier (Condições de Dirichlet):**
  

  $$
  S(x) = \frac{f(x^+) + f(x^-)}{2}
  $$

* **3.4.3. Séries de Senos e de Cossenos (Extensões Ímpar e Par):**
  

  $$
  a_n = \frac{2}{L} \int_{0}^{L} f(x)\cos\left(\frac{n\pi x}{L}\right)\,dx \quad (\text{Cossenos}), \qquad b_n = \frac{2}{L} \int_{0}^{L} f(x)\sin\left(\frac{n\pi x}{L}\right)\,dx \quad (\text{Senos})
  $$

### 3.5. Equações Diferenciais Parciais Clássicas

* **3.5.1. Método de Separação de Variáveis:**
  

  $$
  u(x, t) = X(x)T(t) \quad \text{ou} \quad u(x, y) = X(x)Y(y)
  $$

* **3.5.2. Equação do Calor (1D):**
  

  $$
  \frac{\partial u}{\partial t} = \alpha^2 \frac{\partial^2 u}{\partial x^2}
  $$

* **3.5.3. Equação da Onda (1D):**
  

  $$
  \frac{\partial^2 u}{\partial t^2} = c^2 \frac{\partial^2 u}{\partial x^2}
  $$

* **3.5.4. Equação de Laplace (Problema de Dirichlet no Retângulo e no Círculo):**
  

  $$
  \nabla^2 u = \frac{\partial^2 u}{\partial x^2} + \frac{\partial^2 u}{\partial y^2} = 0 \quad (\text{Retângulo}), \qquad \frac{\partial^2 u}{\partial r^2} + \frac{1}{r}\frac{\partial u}{\partial r} + \frac{1}{r^2}\frac{\partial^2 u}{\partial \theta^2} = 0 \quad (\text{Círculo})
  $$

## 4. Sinais e Sistemas

### 4.1. Sinais e suas Classificações

* **4.1.1. Energia e Potência Média (Tempo Contínuo e Tempo Discreto):**
  

  $$
  E_\infty = \int_{-\infty}^{\infty} \vert{}x(t)\vert{}^2\,dt, \qquad P_\infty = \lim_{T \to \infty} \frac{1}{2T} \int_{-T}^{T} \vert{}x(t)\vert{}^2\,dt
  $$

  $$
  E_\infty = \sum_{n=-\infty}^{\infty} \vert{}x[n]\vert{}^2, \qquad P_\infty = \lim_{N \to \infty} \frac{1}{2N+1} \sum_{n=-N}^{N} \vert{}x[n]\vert{}^2
  $$

* **4.1.2. Sinais Básicos (Impulso, Degrau e Exponencial Complexa):**
  

  $$
  \delta[n] = u[n] - u[n-1], \qquad \delta(t) = \frac{du(t)}{dt}, \qquad x(t) = C e^{st}, \quad x[n] = C z^n
  $$

* **4.1.3. Fórmulas de Somatórios (Séries Geométricas Finita e Infinita):**
  

  $$
  \sum_{n=0}^{N-1} \alpha^n = \frac{1 - \alpha^N}{1 - \alpha} \quad (\alpha \neq 1), \qquad \sum_{n=0}^{\infty} \alpha^n = \frac{1}{1 - \alpha} \quad (\vert{}\alpha\vert{} < 1)
  $$

### 4.2. Sistemas e suas Classificações

* **4.2.1. Linearidade e Invariância no Tempo (Sistemas LIT):**
  

  $$
  T\{a x_1(t) + b x_2(t)\} = a y_1(t) + b y_2(t), \qquad y(t - t_0) = T\{x(t - t_0)\}
  $$

* **4.2.2. Causalidade e Estabilidade BIBO:**
  

  $$
  \vert{}x(t)\vert{} \le B_x < \infty \implies \vert{}y(t)\vert{} \le B_y < \infty \iff \int_{-\infty}^{\infty} \vert{}h(t)\vert{}\,dt < \infty \quad \text{ou} \quad \sum_{n=-\infty}^{\infty} \vert{}h[n]\vert{} < \infty
  $$

### 4.3. Respostas de Sistemas em Tempo Contínuo

* **4.3.1. Resposta ao Impulso e Integral de Convolução:**
  

  $$
  y(t) = x(t) * h(t) = \int_{-\infty}^{\infty} x(\tau) h(t - \tau)\,d\tau
  $$

* **4.3.2. Equações Diferenciais Lineares com Coeficientes Constantes (LCCDE):**
  

  $$
  \sum_{k=0}^{N} a_k \frac{d^k y(t)}{dt^k} = \sum_{k=0}^{M} b_k \frac{d^k x(t)}{dt^k}
  $$

### 4.4. Respostas de Sistemas em Tempo Discreto

* **4.4.1. Resposta ao Impulso e Soma de Convolução:**
  

  $$
  y[n] = x[n] * h[n] = \sum_{k=-\infty}^{\infty} x[k] h[n - k]
  $$

* **4.4.2. Equações a Diferenças Finitas Lineares com Coeficientes Constantes:**
  

  $$
  \sum_{k=0}^{N} a_k y[n - k] = \sum_{k=0}^{M} b_k x[n - k]
  $$

### 4.5. Funções de Transferência em Tempo Contínuo

* **4.5.1. Definição e Obtenção via EDO (Polos e Zeros):**
  

  $$
  H(s) = \frac{Y(s)}{X(s)} = \frac{\sum_{k=0}^{M} b_k s^k}{\sum_{k=0}^{N} a_k s^k} = K \frac{\prod_{i=1}^{M} (s - z_i)}{\prod_{j=1}^{N} (s - p_j)}
  $$

* **4.5.2. Sistemas de 1ª e 2ª Ordem:**
  

  $$
  H_1(s) = \frac{K}{\tau s + 1}, \qquad H_2(s) = \frac{K \omega_n^2}{s^2 + 2\zeta\omega_n s + \omega_n^2}
  $$

* **4.5.3. Critério de Estabilidade de Routh-Hurwitz:**
  

  $$
  D(s) = a_n s^n + a_{n-1} s^{n-1} + \dots + a_1 s + a_0 = 0 \implies \text{Todos os elementos da 1ª coluna de Routh } > 0
  $$

* **4.5.4. Álgebra de Diagramas de Blocos (Realimentação Negativa):**
  

  $$
  H_{\text{malha fechada}}(s) = \frac{G(s)}{1 + G(s)H(s)}
  $$

### 4.6. Transformada Z

* **4.6.1. Definição Bilateral e Unilateral:**
  

  $$
  X(z) = \mathcal{Z}\{x[n]\} = \sum_{n=-\infty}^{\infty} x[n] z^{-n}
  $$

* **4.6.2. Transformada Z Inversa (Integral de Contorno):**
  

  $$
  x[n] = \mathcal{Z}^{-1}\{X(z)\} = \frac{1}{2\pi j} \oint_{C} X(z) z^{n-1}\,dz
  $$

* **4.6.3. Propriedades de Deslocamento e Convolução:**
  

  $$
  \mathcal{Z}\{x[n - n_0]\} = z^{-n_0} X(z), \qquad \mathcal{Z}\{x[n] * h[n]\} = X(z) \cdot H(z)
  $$

### 4.7. Funções de Transferência em Tempo Discreto

* **4.7.1. Definição e Obtenção via Equação a Diferenças:**
  

  $$
  H(z) = \frac{Y(z)}{X(z)} = \frac{\sum_{k=0}^{M} b_k z^{-k}}{\sum_{k=0}^{N} a_k z^{-k}} = K \frac{\prod_{i=1}^{M} (1 - z_i z^{-1})}{\prod_{j=1}^{N} (1 - p_j z^{-1})}
  $$

* **4.7.2. Estabilidade Causal no Plano** $Z$**:**
  

  $$
  \vert{}p_j\vert{} < 1 \quad \forall j \quad (\text{Todos os polos estritamente dentro do círculo unitário})
  $$

### 4.8. Análise de Fourier em Tempo Discreto

* **4.8.1. Série de Fourier em Tempo Discreto (DTFS - Período** $N$**):**
  

  $$
  x[n] = \sum_{k=\langle N \rangle} a_k e^{j k \Omega_0 n}, \qquad a_k = \frac{1}{N} \sum_{n=\langle N \rangle} x[n] e^{-j k \Omega_0 n}, \qquad \Omega_0 = \frac{2\pi}{N}
  $$

* **4.8.2. Transformada de Fourier em Tempo Discreto (DTFT):**
  

  $$
  X(e^{j\Omega}) = \sum_{n=-\infty}^{\infty} x[n] e^{-j\Omega n}, \qquad x[n] = \frac{1}{2\pi} \int_{2\pi} X(e^{j\Omega}) e^{j\Omega n}\,d\Omega
  $$

* **4.8.3. Transformação Bilinear (Mapeamento** $s \leftrightarrow z$**):**
  

  $$
  s = \frac{2}{T_s} \left(\frac{1 - z^{-1}}{1 + z^{-1}}\right)
  $$

* **4.8.4. Transformada Discreta e Rápida de Fourier (DFT / FFT):**
  

  $$
  X[k] = \sum_{n=0}^{N-1} x[n] W_N^{kn}, \qquad W_N = e^{-j \frac{2\pi}{N}}
  $$

### 4.9. Espaço de Estados

* **4.9.1. Representação em Tempo Contínuo e sua Solução:**
  

  $$
  \begin{cases} \dot{\mathbf{x}}(t) = \mathbf{A}\mathbf{x}(t) + \mathbf{B}\mathbf{u}(t) \\ \mathbf{y}(t) = \mathbf{C}\mathbf{x}(t) + \mathbf{D}\mathbf{u}(t) \end{cases}, \qquad \mathbf{x}(t) = e^{\mathbf{A}(t - t_0)}\mathbf{x}(t_0) + \int_{t_0}^{t} e^{\mathbf{A}(t - \tau)}\mathbf{B}\mathbf{u}(\tau)\,d\tau
  $$

* **4.9.2. Representação em Tempo Discreto e sua Solução:**
  

  $$
  \begin{cases} \mathbf{x}[n+1] = \mathbf{A}_d\mathbf{x}[n] + \mathbf{B}_d\mathbf{u}[n] \\ \mathbf{y}[n] = \mathbf{C}_d\mathbf{x}[n] + \mathbf{D}_d\mathbf{u}[n] \end{cases}, \qquad \mathbf{x}[n] = \mathbf{A}_d^n \mathbf{x}[0] + \sum_{k=0}^{n-1} \mathbf{A}_d^{n-1-k}\mathbf{B}_d\mathbf{u}[k]
  $$

## 5. Cálculo 3

### 5.1. Integrais Múltiplas

* **5.1.1. Integral Imprópria:**
  

  $$
  \int_{a}^{\infty} f(x)\,dx = \lim_{b \to \infty} \int_{a}^{b} f(x)\,dx
  $$

* **5.1.2. Integral Dupla e Teorema de Fubini:**
  

  $$
  \iint_{R} f(x, y)\,dA = \int_{a}^{b} \int_{c}^{d} f(x, y)\,dy\,dx = \int_{c}^{d} \int_{a}^{b} f(x, y)\,dx\,dy
  $$

* **5.1.3. Mudança de Variáveis e Coordenadas Polares (Jacobiano):**
  

  $$
  \iint_{R} f(x, y)\,dx\,dy = \iint_{S} f(x(u,v), y(u,v)) \left\vert{}\frac{\partial(x,y)}{\partial(u,v)}\right\vert{}\,du\,dv
  $$

  $$
  \iint_{R} f(x, y)\,dA = \iint_{D} f(r\cos\theta, r\sin\theta)\,r\,dr\,d\theta
  $$

* **5.1.4. Integrais Triplas (Coordenadas Cilíndricas e Esféricas):**
  

  $$
  dV = r\,dz\,dr\,d\theta \quad (\text{Cilíndricas}), \qquad dV = \rho^2 \sin\phi\,d\rho\,d\phi\,d\theta \quad (\text{Esféricas})
  $$

* **5.1.5. Aplicações (Massa, Centro de Massa e Momento de Inércia):**
  

  $$
  M = \iiint_{E} \rho(x,y,z)\,dV, \qquad \bar{x} = \frac{1}{M}\iiint_{E} x\rho\,dV, \qquad I_z = \iiint_{E} (x^2 + y^2)\rho\,dV
  $$

### 5.2. Campos Vetoriais e Operadores Diferenciais

* **5.2.1. Operador Nabla (**$\nabla$**), Gradiente, Rotacional, Divergente e Laplaciano:**
  

  $$
  \nabla = \frac{\partial}{\partial x}\mathbf{i} + \frac{\partial}{\partial y}\mathbf{j} + \frac{\partial}{\partial z}\mathbf{k}
  $$

  $$
  \text{rot}\,\mathbf{F} = \nabla \times \mathbf{F}, \qquad \text{div}\,\mathbf{F} = \nabla \cdot \mathbf{F}, \qquad \nabla^2 f = \nabla \cdot (\nabla f) = \frac{\partial^2 f}{\partial x^2} + \frac{\partial^2 f}{\partial y^2} + \frac{\partial^2 f}{\partial z^2}
  $$

### 5.3. Curvas no $\mathbb{R}^2$ e no $\mathbb{R}^3$

* **5.3.1. Parametrização, Velocidade, Aceleração e Comprimento de Arco:**
  

  $$
  \mathbf{r}(t) = x(t)\mathbf{i} + y(t)\mathbf{j} + z(t)\mathbf{k}, \qquad \mathbf{v}(t) = \mathbf{r}'(t), \qquad \mathbf{a}(t) = \mathbf{r}''(t)
  $$

  $$
  L = \int_{a}^{b} \Vert{}\mathbf{r}'(t)\Vert{}\,dt = \int_{a}^{b} \sqrt{\left(\frac{dx}{dt}\right)^2 + \left(\frac{dy}{dt}\right)^2 + \left(\frac{dz}{dt}\right)^2}\,dt
  $$

### 5.4. Integrais de Linha

* **5.4.1. Integral de Linha de Função Escalar e de Campo Vetorial:**
  

  $$
  \int_{C} f(x,y,z)\,ds = \int_{a}^{b} f(\mathbf{r}(t)) \Vert{}\mathbf{r}'(t)\Vert{}\,dt, \qquad \int_{C} \mathbf{F} \cdot d\mathbf{r} = \int_{a}^{b} \mathbf{F}(\mathbf{r}(t)) \cdot \mathbf{r}'(t)\,dt
  $$

* **5.4.2. Campos Conservativos e Teorema Fundamental das Integrais de Linha:**
  

  $$
  \mathbf{F} = \nabla f \iff \nabla \times \mathbf{F} = \mathbf{0} \text{ (em domínio simplesmente conexo)} \implies \int_{C} \nabla f \cdot d\mathbf{r} = f(\mathbf{r}(b)) - f(\mathbf{r}(a))
  $$

* **5.4.3. Teorema de Green:**
  

  $$
  \oint_{C} (P\,dx + Q\,dy) = \iint_{D} \left(\frac{\partial Q}{\partial x} - \frac{\partial P}{\partial y}\right)\,dA
  $$

### 5.5. Superfície

* **5.5.1. Parametrização, Plano Tangente e Área de Superfície:**
  

  $$
  \mathbf{r}(u, v) = x(u, v)\mathbf{i} + y(u, v)\mathbf{j} + z(u, v)\mathbf{k}, \qquad \mathbf{n} = \mathbf{r}_u \times \mathbf{r}_v
  $$

  $$
  A(S) = \iint_{D} \Vert{}\mathbf{r}_u \times \mathbf{r}_v\Vert{}\,dA
  $$

### 5.6. Integrais de Superfície

* **5.6.1. Integral de Superfície de Função Escalar e de Campo Vetorial (Fluxo):**
  

  $$
  \iint_{S} f(x,y,z)\,dS = \iint_{D} f(\mathbf{r}(u,v)) \Vert{}\mathbf{r}_u \times \mathbf{r}_v\Vert{}\,dA, \qquad \iint_{S} \mathbf{F} \cdot d\mathbf{S} = \iint_{D} \mathbf{F} \cdot (\mathbf{r}_u \times \mathbf{r}_v)\,dA
  $$

* **5.6.2. Teorema de Stokes:**
  

  $$
  \oint_{\partial S} \mathbf{F} \cdot d\mathbf{r} = \iint_{S} (\nabla \times \mathbf{F}) \cdot d\mathbf{S}
  $$

* **5.6.3. Teorema de Gauss (Teorema da Divergência):**
  

  $$
  \oiint_{\partial E} \mathbf{F} \cdot d\mathbf{S} = \iiint_{E} (\nabla \cdot \mathbf{F})\,dV
  $$

## 6. Eletromagnetismo

### 6.1. Análise Vetorial

* **6.1.1. Produtos Escalar e Vetorial:**
  

  $$
  \mathbf{A} \cdot \mathbf{B} = \vert{}\mathbf{A}\vert{}\vert{}\mathbf{B}\vert{}\cos\theta, \qquad \vert{}\mathbf{A} \times \mathbf{B}\vert{} = \vert{}\mathbf{A}\vert{}\vert{}\mathbf{B}\vert{}\sin\theta
  $$

* **6.1.2. Elemento Diferencial de Comprimento (**$d\mathbf{l}$**) em Coordenadas Cartesianas, Cilíndricas e Esféricas:**
  

  $$
  d\mathbf{l} = dx\,\mathbf{a}_x + dy\,\mathbf{a}_y + dz\,\mathbf{a}_z \quad (\text{Cartesiana})
  $$

  $$
  d\mathbf{l} = d\rho\,\mathbf{a}_\rho + \rho\,d\phi\,\mathbf{a}_\phi + dz\,\mathbf{a}_z \quad (\text{Cilíndrica})
  $$

  $$
  d\mathbf{l} = dr\,\mathbf{a}_r + r\,d\theta\,\mathbf{a}_\theta + r\sin\theta\,d\phi\,\mathbf{a}_\phi \quad (\text{Esférica})
  $$

### 6.2. Campo Elétrico Estacionário

* **6.2.1. Lei de Coulomb e Intensidade de Campo Elétrico** $\mathbf{E}$**:**
  

  $$
  \mathbf{F}_{12} = \frac{Q_1 Q_2}{4\pi\varepsilon_0 R^2} \mathbf{a}_{R_{12}}, \qquad \mathbf{E}(\mathbf{r}) = \frac{1}{4\pi\varepsilon_0} \int \frac{\rho_v(\mathbf{r}')(\mathbf{r} - \mathbf{r}')}{\vert{}\mathbf{r} - \mathbf{r}'\vert{}^3}\,dv'
  $$

* **6.2.2. Densidade de Fluxo Elétrico** $\mathbf{D}$ **e Lei de Gauss (Integral e Diferencial):**
  

  $$
  \mathbf{D} = \varepsilon_0 \mathbf{E}, \qquad \Psi = \oint_{S} \mathbf{D} \cdot d\mathbf{S} = Q_{\text{env}}, \qquad \nabla \cdot \mathbf{D} = \rho_v
  $$

### 6.3. Energia e Potencial Elétrico

* **6.3.1. Potencial Elétrico** $V$ **e Relação com o Campo** $\mathbf{E}$**:**
  

  $$
  V_{AB} = -\int_{B}^{A} \mathbf{E} \cdot d\mathbf{l}, \qquad \mathbf{E} = -\nabla V, \qquad \nabla \times \mathbf{E} = \mathbf{0}
  $$

* **6.3.2. Energia Eletrostática Armazenada:**
  

  $$
  W_E = \frac{1}{2} \iiint_{V} \mathbf{D} \cdot \mathbf{E}\,dv = \frac{1}{2} \iiint_{V} \varepsilon \vert{}\mathbf{E}\vert{}^2\,dv
  $$

### 6.4. Campo Elétrico em Meio Material

* **6.4.1. Densidade de Corrente, Lei de Ohm Pontual e Equação da Continuidade:**
  

  $$
  \mathbf{J} = \sigma \mathbf{E}, \qquad I = \int_{S} \mathbf{J} \cdot d\mathbf{S}, \qquad \nabla \cdot \mathbf{J} = -\frac{\partial \rho_v}{\partial t}
  $$

* **6.4.2. Polarização Elétrica** $\mathbf{P}$ **e Permissividade:**
  

  $$
  \mathbf{D} = \varepsilon_0 \mathbf{E} + \mathbf{P} = \varepsilon_0 (1 + \chi_e) \mathbf{E} = \varepsilon_0 \varepsilon_r \mathbf{E} = \varepsilon \mathbf{E}
  $$

### 6.5. Dielétricos e Capacitância

* **6.5.1. Condições de Fronteira Dielétrico-Dielétrico:**
  

  $$
  E_{1t} = E_{2t}, \qquad D_{1n} - D_{2n} = \rho_s
  $$

* **6.5.2. Capacitância e Energia no Capacitor:**
  

  $$
  C = \frac{Q}{V} = \frac{\oint_{S} \varepsilon \mathbf{E} \cdot d\mathbf{S}}{-\int \mathbf{E} \cdot d\mathbf{l}}, \qquad W_E = \frac{1}{2} C V^2
  $$

### 6.6. Equações de Poisson e Laplace

* **6.6.1. Equação de Poisson e Equação de Laplace (para** $\rho_v = 0$**):**
  

  $$
  \nabla^2 V = -\frac{\rho_v}{\varepsilon} \quad (\text{Poisson}), \qquad \nabla^2 V = 0 \quad (\text{Laplace})
  $$

### 6.7. Campo Magnético Estacionário

* **6.7.1. Lei de Biot-Savart:**
  

  $$
  \mathbf{H} = \oint_{L} \frac{I\,d\mathbf{l} \times \mathbf{a}_R}{4\pi R^2}
  $$

* **6.7.2. Lei Circuital de Ampère (Integral e Diferencial):**
  

  $$
  \oint_{L} \mathbf{H} \cdot d\mathbf{l} = I_{\text{env}}, \qquad \nabla \times \mathbf{H} = \mathbf{J}
  $$

* **6.7.3. Densidade de Fluxo Magnético** $\mathbf{B}$ **e Potencial Vetor Magnético** $\mathbf{A}$**:**
  

  $$
  \mathbf{B} = \mu_0 \mathbf{H}, \qquad \Psi_m = \oint_{S} \mathbf{B} \cdot d\mathbf{S} = 0, \qquad \nabla \cdot \mathbf{B} = 0, \qquad \mathbf{B} = \nabla \times \mathbf{A}
  $$

### 6.8. Força, Materiais, Dispositivos Magnéticos e Indutância

* **6.8.1. Força de Lorentz:**
  

  $$
  \mathbf{F} = Q(\mathbf{E} + \mathbf{v} \times \mathbf{B}), \qquad d\mathbf{F} = I\,d\mathbf{l} \times \mathbf{B}
  $$

* **6.8.2. Magnetização** $\mathbf{M}$ **e Permeabilidade:**
  

  $$
  \mathbf{B} = \mu_0 (\mathbf{H} + \mathbf{M}) = \mu_0 (1 + \chi_m)\mathbf{H} = \mu_0 \mu_r \mathbf{H} = \mu \mathbf{H}
  $$

* **6.8.3. Indutância Própria, Mútua e Energia Magnetostática:**
  

  $$
  L = \frac{N \Psi_m}{I}, \qquad M_{12} = \frac{N_2 \Psi_{12}}{I_1}, \qquad W_M = \frac{1}{2} L I^2 = \frac{1}{2} \iiint_{V} \mathbf{B} \cdot \mathbf{H}\,dv
  $$

### 6.9. Campos Variantes no Tempo e Equações de Maxwell

* **6.9.1. Lei de Faraday da Indução Eletromagnética:**
  

  $$
  V_{\text{fem}} = -\frac{d\Psi_m}{dt} = -\int_{S} \frac{\partial \mathbf{B}}{\partial t} \cdot d\mathbf{S}
  $$

* **6.9.2. Corrente de Deslocamento** $\mathbf{J}_d$**:**
  

  $$
  \mathbf{J}_d = \frac{\partial \mathbf{D}}{\partial t}
  $$

* **6.9.3. Equações de Maxwell (Formas Diferencial e Integral):**

| Lei | Forma Diferencial | Forma Integral | 
| ----- | ----- | ----- | 
| **Lei de Gauss (Elétrica)** | $$ \nabla \cdot \mathbf{D} = \rho_v $$ | $$ \oint_{S} \mathbf{D} \cdot d\mathbf{S} = \iiint_{V} \rho_v\,dv $$ | 
| **Lei de Gauss (Magnética)** | $$ \nabla \cdot \mathbf{B} = 0 $$ | $$ \oint_{S} \mathbf{B} \cdot d\mathbf{S} = 0 $$ | 
| **Lei de Faraday** | $$ \nabla \times \mathbf{E} = -\frac{\partial \mathbf{B}}{\partial t} $$ | $$ \oint_{L} \mathbf{E} \cdot d\mathbf{l} = -\int_{S} \frac{\partial \mathbf{B}}{\partial t} \cdot d\mathbf{S} $$ | 
| **Lei de Ampère-Maxwell** | $$ \nabla \times \mathbf{H} = \mathbf{J} + \frac{\partial \mathbf{D}}{\partial t} $$ | $$ \oint_{L} \mathbf{H} \cdot d\mathbf{l} = \int_{S} \left(\mathbf{J} + \frac{\partial \mathbf{D}}{\partial t}\right) \cdot d\mathbf{S} $$ | 

---
layout: page
---
<script defer src="https://cdn.jsdelivr.net/npm/mathjax@4/tex-chtml.js"></script>
<div>
{% raw %}
Định thức: \(\det: K^{n\times n} \to K\)
$$
\begin{cases}
\det (...,\overbrace{a+b}^{i},...) = \det (...,\overbrace{a}^{i},...) + \det (...,\overbrace{b}^{i},...) \\
\det (...,\overbrace{ka}^{i},...) = k\det (...,\overbrace{a}^{i},...)\\
\det (...,\overbrace{a}^{i},...,\overbrace{a}^j,...) = 0\\
\det (I) = 0\\
\end{cases}
$$
Tính chất 1:
$$
\det (...,\overbrace{a_i+k\times a_j}^{i},...,\overbrace{a_j}^{j},...) = \det (...,\overbrace{a_i}^{i},...,\overbrace{a_j}^{j},...) \\
$$

Excercises 1: Integers 1798,2139,3255,4867 are divisible by 31. Show that the fourth determinant
$$
\left| \begin{matrix}
	1&		7&		9&		8\\
	2&		1&		3&		9\\
	3&		2&		5&		5\\
	4&		8&		6&		7\\
\end{matrix} \right|
$$
is divisible by 31 without calculating it.

VD 2: Tính định thức sau.
$$
\begin{vmatrix}
-2a & a+b & a+c \\
b+a & -2b & b+c \\
c+a & c+b & -2c  \\
\end{vmatrix}
$$
VD 3: [Aops](https://artofproblemsolving.com/community/q1h3837821p38223594) Let \(M_n\) be the \(n\times n\) matrix with all \(1\)'s along the main diagonal, directly above the main diagonal and directly below the main diagonal and \(0\)'s everywhere else. For example,
$$
M_3=
\begin{pmatrix}
1&1&0\\
1&1&1\\
0&1&1
\end{pmatrix},
\qquad
M_4=
\begin{pmatrix}
1&1&0&0\\
1&1&1&0\\
0&1&1&1\\
0&0&1&1
\end{pmatrix}.
$$
Find \(\det M_n\).


Chứng minh sự tồn tại của định thức:
Với
$$
A_1=a_{11}E_1+a_{12}E_2+...+a_{1n}E_n\\
A_2=a_{21}E_1+a_{22}E_2+...+a_{2n}E_n\\
\vdots\\
A_n=a_{n1}E_1+a_{n2}E_2+...+a_{nn}E_n\\
$$
Ta có
$$
\det (A)=\det(A_1, A_2, ..., A_n)=\sum_{i_1=1}^n a_{{i_1}1}\det (E_{i_1},A_2,...,A_n)\\
=\sum_{i_1=1}^n ... \sum_{i_n=1}^n a_{{i_1}1} ... a_{{i_n}n}\det (E_{i_1}, E_{i_2}, ..., E_{i_n})\\
=\sum_{\sigma} a_{\sigma{1}1} ... a_{{\sigma(n)}n}\det (E_{\sigma(1)}, E_{\sigma(2)}, ..., E_{\sigma(n)})\\
=\sum_{\sigma} a_{\sigma{1}1} ... a_{{\sigma(n)}n}\epsilon(\sigma)\\
$$


Tính chất 3:
$$
\det (A) \det (B) = \det (AB)
$$

Let \(n\) be an odd positive integer and let \(A\) and \(B\) be complex \(n\times n\) matrices such that \(A\), \(B\), \(A-B\) are all invertible and \((A-B)^{-1} = A^{-1} - B^{-1}\). Prove that \(\det A\det B = -(\det(A-B))^2\).

{% endraw %}
</div>
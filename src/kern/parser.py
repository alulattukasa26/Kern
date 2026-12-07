### IMPORTS ###
from .tokens import (
    Token, 
    TokenType
)

from .errors import (
    KernSyntaxError
)
from .ast_nodes import (
    Expr,
    BinaryOpNode,
    Stmt,
    TypeSpec,
    LiteralNode,
    VarAccessNode,
    VarDeclStmt,
    OutputStmt,
    IndexAccessNode,
    CallExprNode,
    AssignStmt,
    SwapStmt,
    ArrayLiteralNode,
    UnaryOpNode,
    IfStmt,
    WhileStmt,
    ForStmt,
    Param, 
    FnDeclStmt, 
    ReturnStmt,
    SliceAccessNode,
    MethodCallNode,
    ExprStmt,
    ImportStmt,
    CheckStmt,
    AlgoStmt
)

# SOME FUNCTIONS ARE NOT EXPLAINED DUE TO THE LARGE FILE AND TIME WASTE #

class Parser:
    def __init__(self, tokens: list[Token]):
        self.tokens = tokens
        self.pos = 0
    
    def _current(self) -> Token:
        return self.tokens[self.pos] if self.pos < len(self.tokens) else self.tokens[-1]
    
    def _advance(self) -> Token:
        curr = self._current()
        self.pos += 1
        return curr
    
    def _expect(self, token_type: TokenType, error_msg: str) -> Token:
        curr_tok = self._current()
        if curr_tok.type == token_type:
            self._advance()
            return curr_tok
        else:
            raise KernSyntaxError(error_msg, curr_tok.line, curr_tok.column)

    def _parse_unary(self) -> Expr:
        if self._current().type in (TokenType.NOT, TokenType.MINUS):
            op_token = self._advance()
            operand = self._parse_unary()
            return UnaryOpNode(op_token.type, operand, line=op_token.line, column=op_token.column)
        return self._parse_primary()

    def _parse_term(self) -> Expr:
        left = self._parse_unary()
        while self._current().type in (TokenType.MUL, TokenType.DIV, TokenType.MOD):
            op_token = self._advance()
            right = self._parse_unary()
            left = BinaryOpNode(left, op_token.type, right, line=op_token.line, column=op_token.column)
        return left

    def _parse_expr(self) -> Expr:
        left = self._parse_term()
        while self._current().type in (TokenType.PLUS, TokenType.MINUS):
            op_token = self._advance()
            right = self._parse_term()
            left = BinaryOpNode(left, op_token.type, right, line=op_token.line, column=op_token.column)
        return left

    def _parse_comparison(self) -> Expr:
        left = self._parse_expr()
        while self._current().type in (TokenType.EQ, TokenType.NEQ, TokenType.LT, TokenType.GT, TokenType.LTE, TokenType.GTE):
            op_token = self._advance()
            right = self._parse_expr()
            left = BinaryOpNode(left, op_token.type, right, line=op_token.line, column=op_token.column)
        return left

    def _parse_condition(self) -> Expr:
        if self._current().type == TokenType.LBRACKET:
            self._advance()
            cond = self._parse_or()
            self._expect(TokenType.RBRACKET, "Expected ']' after condition")
            return cond
        elif self._current().type == TokenType.LPAREN:
            self._advance()
            cond = self._parse_or()
            self._expect(TokenType.RPAREN, "Expected ')' after condition")
            return cond
        else:
            raise KernSyntaxError("Expected '[' or '(' before condition", self._current().line, self._current().column)

    def _parse_type_spec(self) -> TypeSpec:
        if self._current().type in (
            TokenType.TYPE_INT,
            TokenType.TYPE_FLOAT,
            TokenType.TYPE_STR,
            TokenType.TYPE_BOOL,
            TokenType.TYPE_LIST,
        ):
            type_token = self._advance()
            return TypeSpec(base_type=type_token.value)

        elif self._current().type == TokenType.TYPE_ARRAY:
            self._advance()
            self._expect(TokenType.LBRACKET, "Expected '[' after 'array'")
            if self._current().type in (
                TokenType.TYPE_INT,
                TokenType.TYPE_FLOAT,
                TokenType.TYPE_STR,
                TokenType.TYPE_BOOL,
            ):
                elem_token = self._advance()
                self._expect(TokenType.RBRACKET, "Expected ']' after array element type")
                return TypeSpec(base_type="array", elem_type=elem_token.value)
            else:
                raise KernSyntaxError(
                    f"Invalid array element type: '{self._current().value}'",
                    self._current().line,
                    self._current().column,
                )
        else:
            raise KernSyntaxError(
                f"Expected type name, got '{self._current().value}'",
                self._current().line,
                self._current().column,
            )


    def _parse_block(self) -> list[Stmt]:
        self._expect(TokenType.LBRACE, "Expected '{' to start block")
        statemenets: list[Stmt] = []
        while self._current().type != TokenType.RBRACE and self._current().type != TokenType.EOF:
            if self._current().type == TokenType.NEWLINE:
                self._advance()
                continue
            statemenets.append(self._parse_statement())
        self._expect(TokenType.RBRACE, "Expected '}' at the end of block")
        return statemenets

    def _parse_not(self) -> Expr:
        if self._current().type in (TokenType.NOT, TokenType.MINUS):
            op_token = self._advance()
            operand = self._parse_not()
            return UnaryOpNode(op_token.type, operand, line=op_token.line, column=op_token.column)
        else:
            return self._parse_comparison()

    def _parse_and(self) -> Expr:
        left = self._parse_comparison()
        while self._current().type == TokenType.AND:
            op_token = self._advance()
            right = self._parse_comparison()
            left = BinaryOpNode(left, op_token.type, right, line=op_token.line, column=op_token.column)
        return left

    def _parse_or(self) -> Expr:
        left = self._parse_and()
        while self._current().type == TokenType.OR:
            op_token = self._advance()
            right = self._parse_and()
            left = BinaryOpNode(left, op_token.type, right, line=op_token.line, column=op_token.column)
        return left

    def _parse_call_args(self, func_name: str) -> list[Expr]:
        self._expect(TokenType.LPAREN, f"Expected '(' after '{func_name}'")
        args: list[Expr] = []
        if self._current().type != TokenType.RPAREN:
            while True:
                args.append(self._parse_or())
                if self._current().type == TokenType.COMMA:
                    self._advance()
                    continue
                else:
                    break
        self._expect(TokenType.RPAREN, f"Expected ')' after '{func_name}' arguments")
        return args

    def _parse_primary(self) -> Expr:
        token = self._current()
        node: Expr

        if token.type in (TokenType.INT, TokenType.FLOAT, TokenType.STRING, TokenType.BOOL):
            self._advance()
            node = LiteralNode(token.value, line=token.line, column=token.column)

        elif token.type == TokenType.LPAREN:
            self._advance()
            node = self._parse_or()
            self._expect(TokenType.RPAREN, "Expected ')' after expression")

        elif token.type == TokenType.LBRACKET:
            self._advance()
            elements: list[Expr] = []
            if self._current().type != TokenType.RBRACKET:
                while True:
                    elements.append(self._parse_or())
                    if self._current().type == TokenType.COMMA:
                        self._advance()
                        continue
                    else:
                        break
            self._expect(TokenType.RBRACKET, "Expected ']' after array elements")
            node = ArrayLiteralNode(elements, line=token.line, column=token.column)

        elif token.type in (TokenType.TYPE_INT, TokenType.TYPE_FLOAT, TokenType.TYPE_STR):
            self._advance()
            args = self._parse_call_args(token.value)
            node = CallExprNode(token.value, args, line=token.line, column=token.column)

        elif token.type in (TokenType.MIN, TokenType.MAX, TokenType.LEN):
            self._advance()
            args = self._parse_call_args(token.value)
            node = CallExprNode(token.value, args, line=token.line, column=token.column)

        elif token.type == TokenType.IDENT:
            self._advance()
            if self._current().type == TokenType.LPAREN:
                args = self._parse_call_args(token.value)
                node = CallExprNode(token.value, args, line=token.line, column=token.column)
            else:
                node = VarAccessNode(token.value, line=token.line, column=token.column)

        else:
            raise KernSyntaxError(f"Unexpected token: {token.value}", token.line, token.column)

        while self._current().type in (TokenType.LBRACKET, TokenType.DOT):
            if self._current().type == TokenType.LBRACKET:
                self._advance()
                if self._current().type == TokenType.COLON:
                    self._advance()
                    end = None if self._current().type == TokenType.RBRACKET else self._parse_or()
                    self._expect(TokenType.RBRACKET, "Expected ']' after slice")
                    node = SliceAccessNode(node, None, end, line=token.line, column=token.column)
                else:
                    first_expr = self._parse_or()
                    if self._current().type == TokenType.COLON:
                        self._advance()
                        end = None if self._current().type == TokenType.RBRACKET else self._parse_or()
                        self._expect(TokenType.RBRACKET, "Expected ']' after slice")
                        node = SliceAccessNode(node, first_expr, end, line=token.line, column=token.column)
                    else:
                        self._expect(TokenType.RBRACKET, "Expected ']' after array index")
                        node = IndexAccessNode(node, first_expr, line=token.line, column=token.column)

            elif self._current().type == TokenType.DOT:
                dot_tok = self._advance()
                method_tok = self._expect(TokenType.IDENT, "Expected method name after '.'")
                args = self._parse_call_args(method_tok.value)
                node = MethodCallNode(node, method_tok.value, args, line=dot_tok.line, column=dot_tok.column)

        return node

    def _parse_statement(self) -> Stmt:
        token = self._current()
        if token.type == TokenType.VAR:
            var_token = self._advance()
            is_const = False
            if self._current().type == TokenType.CONST:
                self._advance()
                is_const = True
            name_token = self._expect(TokenType.IDENT, "Expected variable name after 'var'")
            self._expect(TokenType.ASSIGN, "Expected '=' after variable name")
            value = self._parse_or()
            return VarDeclStmt(name_token.value, value, type_spec=None, is_const=is_const, line=var_token.line, column=var_token.column)

        elif token.type == TokenType.MAKE:
            make_token = self._advance()
            is_const = False
            if self._current().type == TokenType.CONST:
                self._advance()
                is_const = True
            spec = self._parse_type_spec()
            name_token = self._expect(TokenType.IDENT, "Expected variable name after type")
            self._expect(TokenType.ASSIGN, "Expected '=' after variable name")
            value = self._parse_or()
            return VarDeclStmt(name_token.value, value, type_spec=spec, is_const=is_const, line=make_token.line, column=make_token.column)

        elif token.type == TokenType.SWAP:
            swap_token = self._advance()
            self._expect(TokenType.LPAREN, "Expected '(' after 'swap'")
            left = self._parse_or()
            self._expect(TokenType.COMMA, "Expected ',' between swap arguments")
            right = self._parse_or()
            self._expect(TokenType.RPAREN, "Expected ')' after swap arguments")
            return SwapStmt(left, right, line=swap_token.line, column=swap_token.column)

        elif token.type == TokenType.IDENT:
            target = self._parse_primary()
            if isinstance(target, (CallExprNode, MethodCallNode)):
                return ExprStmt(target, line=token.line, column=token.column)
            if not isinstance(target, (VarAccessNode, IndexAccessNode)):
                raise KernSyntaxError("Invalid assignment target", token.line, token.column)

            op_tok = self._current()
            if op_tok.type == TokenType.ASSIGN:
                self._advance()
                value = self._parse_or()
                return AssignStmt(target, value, line=token.line, column=token.column)
            elif op_tok.type in (TokenType.PLUS_ASSIGN, TokenType.MINUS_ASSIGN):
                self._advance()
                rhs = self._parse_or()
                bin_op = TokenType.PLUS if op_tok.type == TokenType.PLUS_ASSIGN else TokenType.MINUS
                desugared = BinaryOpNode(target, bin_op, rhs, line=op_tok.line, column=op_tok.column)
                return AssignStmt(target, desugared, line=token.line, column=token.column)
            else:
                raise KernSyntaxError("Expected '=', '+=' or '-=' in assignment", op_tok.line, op_tok.column)

        elif token.type == TokenType.OUTPUT:
            out_token = self._advance()
            end_expr: Expr | None = None
            flush_expr: Expr | None = None

            if self._current().type == TokenType.LPAREN:
                self._advance()
                val = self._parse_or()

                while self._current().type == TokenType.COMMA:
                    self._advance()
                    kw_tok = self._expect(TokenType.IDENT, "Expected keyword argument ('end' or 'flush') in output()")
                    self._expect(TokenType.ASSIGN, f"Expected '=' after '{kw_tok.value}'")
                    if kw_tok.value == "end":
                        end_expr = self._parse_or()
                    elif kw_tok.value == "flush":
                        flush_expr = self._parse_or()
                    else:
                        raise KernSyntaxError(
                            f"Unknown parameter '{kw_tok.value}' in output()",
                            kw_tok.line,
                            kw_tok.column,
                        )

                self._expect(TokenType.RPAREN, "Expected ')' after output arguments")
                return OutputStmt(val, end=end_expr, flush=flush_expr, line=out_token.line, column=out_token.column)

            val = self._parse_or()
            return OutputStmt(val, line=out_token.line, column=out_token.column)

        elif token.type == TokenType.IF:
            if_token = self._advance()
            cond = self._parse_condition()
            then_block = self._parse_block()
            else_block = None
            if self._current().type == TokenType.ELSE:
                self._advance()
                else_block = self._parse_block()
            return IfStmt(cond, then_block, else_block, line=if_token.line, column=if_token.column)

        elif token.type == TokenType.WHILE:
            while_token = self._advance()
            cond = self._parse_condition()
            body = self._parse_block()
            return WhileStmt(cond, body, line=while_token.line, column=while_token.column)

        elif token.type == TokenType.FOR:
            for_token = self._advance()
            if self._current().type == TokenType.LBRACKET:
                self._advance()
                close_type = TokenType.RBRACKET
                close_char = "]"
            elif self._current().type == TokenType.LPAREN:
                self._advance()
                close_type = TokenType.RPAREN
                close_char = ")"
            else:
                raise KernSyntaxError("Expected '[' or '(' after 'for'", self._current().line, self._current().column)
            init = self._parse_statement()
            self._expect(TokenType.COMMA, "Expected ',' after loop initializer")
            cond = self._parse_or()
            self._expect(TokenType.COMMA, "Expected ',' after loop condition")
            step = self._parse_statement()
            self._expect(close_type, f"Expected '{close_char}' after loop step")

            body = self._parse_block()
            return ForStmt(init, cond, step, body, line=for_token.line, column=for_token.column)
        
        elif token.type == TokenType.FN:
            fn_token = self._advance()
            name_token = self._expect(TokenType.IDENT, "Expected function name after 'fn'")
            self._expect(TokenType.LPAREN, "Expected '(' after function name")

            params: list[Param] = []
            if self._current().type != TokenType.RPAREN:
                while True:
                    param_type: TypeSpec | None = None
                    if self._current().type in (
                        TokenType.TYPE_INT,
                        TokenType.TYPE_FLOAT,
                        TokenType.TYPE_STR,
                        TokenType.TYPE_BOOL,
                        TokenType.TYPE_LIST,
                        TokenType.TYPE_ARRAY,
                    ):
                        param_type = self._parse_type_spec()

                    param_name = self._expect(TokenType.IDENT, "Expected parameter name")
                    params.append(Param(param_name.value, param_type))

                    if self._current().type == TokenType.COMMA:
                        self._advance()
                        continue
                    else:
                        break

            self._expect(TokenType.RPAREN, "Expected ')' after function parameters")

            return_type: TypeSpec | None = None
            if self._current().type == TokenType.ARROW:
                self._advance()
                return_type = self._parse_type_spec()

            body = self._parse_block()
            return FnDeclStmt(name_token.value, params, return_type, body, line=fn_token.line, column=fn_token.column)

        elif token.type == TokenType.RETURN:
            ret_token = self._advance()
            if self._current().type in (TokenType.NEWLINE, TokenType.RBRACE, TokenType.EOF):
                return ReturnStmt(None, line=ret_token.line, column=ret_token.column)
            value = self._parse_or()
            return ReturnStmt(value, line=ret_token.line, column=ret_token.column)

        elif token.type == TokenType.FROM:
            from_tok = self._advance()

            if self._current().type == TokenType.STRING:
                module_path = self._advance().value
            else:
                parts: list[str] = []
                first_part = self._expect(TokenType.IDENT, "Expected module name or file path after 'from'")
                parts.append(first_part.value)
                while self._current().type == TokenType.DOT:
                    self._advance()
                    next_part = self._expect(TokenType.IDENT, "Expected identifier after '.' in module path")
                    parts.append(next_part.value)
                module_path = ".".join(parts)

            self._expect(TokenType.TAKE, "Expected 'take' after module name")

            if self._current().type == TokenType.MUL:
                self._advance()
                return ImportStmt(module_path, None, line=from_tok.line, column=from_tok.column)

            names: list[str] = []
            while True:
                name_tok = self._expect(TokenType.IDENT, "Expected function or variable name after 'take'")
                names.append(name_tok.value)
                if self._current().type == TokenType.COMMA:
                    self._advance()
                    continue
                break

            return ImportStmt(module_path, names, line=from_tok.line, column=from_tok.column)

        elif token.type == TokenType.CHECK:
            chk_tok = self._advance()
            cond = self._parse_or()
            return CheckStmt(cond, line=chk_tok.line, column=chk_tok.column)

        elif token.type == TokenType.ALGO:
            algo_tok = self._advance()
            name_tok = self._expect(TokenType.STRING, "Expected benchmark name string after 'algo'")
            body = self._parse_block()
            return AlgoStmt(name_tok.value, body, line=algo_tok.line, column=algo_tok.column)

        else:
            raise KernSyntaxError(f"Unexpected statement: '{token.value}'", token.line, token.column)

    
    def parse(self):
        statements: list[Stmt] = []
        while self._current().type != TokenType.EOF:
            if self._current().type == TokenType.NEWLINE:
                self._advance()
                continue
            statements.append(self._parse_statement())
        return statements